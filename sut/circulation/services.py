from datetime import timedelta, date
from django.db import transaction
from django.core.exceptions import ValidationError
from decimal import Decimal
from .models import Loan, Fine, Reservation
from books.models import BookCopy
from users.notifications import create_notification


class CirculationService:

    FINE_PER_DAY = Decimal('5.00')
    MAX_BORROW_DAYS = 14
    MAX_RENEW_DAYS = 7
    MAX_RENEWS = 2

    @staticmethod
    @transaction.atomic
    def borrow_book(user, copy):
        copy.refresh_from_db(from_queryset=BookCopy.objects.select_for_update())
        if user.membership_expiry and user.membership_expiry < date.today():
            raise ValidationError("Library membership has expired.")
        if copy.status == 'Reserved':
            hold = Reservation.objects.select_for_update().filter(
                held_copy=copy, user=user, status='Pending', expiry_date__gte=date.today()
            ).first()
            if not hold:
                raise ValidationError("This copy is reserved for another reader.")
            hold.status = 'Fulfilled'
            hold.held_copy = None
            hold.save(update_fields=['status', 'held_copy'])
        elif copy.status != 'Available':
            raise ValidationError("This book copy is not available.")

        if user.total_fines > 0:
            raise ValidationError("Please clear your outstanding fines before borrowing.")

        active_loans = Loan.objects.filter(user=user, status__in=['Active', 'Overdue']).count()
        if active_loans >= user.borrowing_limit:
            raise ValidationError(f"You have reached your borrowing limit ({user.borrowing_limit} books).")

        due_date = date.today() + timedelta(days=CirculationService.MAX_BORROW_DAYS)

        loan = Loan.objects.create(
            user=user,
            copy=copy,
            due_date=due_date,
            status='Active'
        )

        copy.status = 'Issued'
        copy.save()

        book = copy.book
        book.available_copies = book.copies.filter(status='Available').count()
        book.save()

        # Notification (BEFORE return)
        create_notification(
            user=user,
            title='Book Borrowed Successfully',
            message=f'You borrowed "{copy.book.title}". Due date: {due_date}.',
            notification_type='general',
            link='/circulation/my-books/',
            send_email=False
        )

        return loan

    @staticmethod
    @transaction.atomic
    def return_book(loan):
        loan.refresh_from_db(from_queryset=Loan.objects.select_for_update())
        if loan.status == 'Returned':
            raise ValidationError("This book is already returned.")

        today = date.today()
        loan.return_date = today
        loan.status = 'Returned'

        fine_amount = Decimal('0.00')
        if loan.due_date < today:
            days_overdue = (today - loan.due_date).days
            fine_amount = Decimal(days_overdue) * CirculationService.FINE_PER_DAY
            loan.fine_amount = fine_amount

            Fine.objects.create(
                loan=loan,
                user=loan.user,
                amount=fine_amount,
                status='Unpaid'
            )
            loan.user.total_fines += fine_amount
            loan.user.save()

        loan.save()

        copy = loan.copy
        CirculationService.allocate_copy(copy)

        # Notifications (BEFORE return)
        if fine_amount > 0:
            create_notification(
                user=loan.user,
                title='Fine Applied',
                message=f'A fine of ₹{fine_amount} was applied for overdue book "{loan.copy.book.title}".',
                notification_type='fine',
                link='/fines/',
                send_email=True
            )
        else:
            create_notification(
                user=loan.user,
                title='Book Returned',
                message=f'You successfully returned "{loan.copy.book.title}".',
                notification_type='general',
                link='/circulation/my-books/',
                send_email=False
            )

        return loan, fine_amount

    @staticmethod
    def allocate_copy(copy):
        reservation = Reservation.objects.select_for_update().filter(
            book=copy.book, status='Pending', expiry_date__gte=date.today(), held_copy=None
        ).order_by('reservation_date', 'pk').first()
        copy.status = 'Reserved' if reservation else 'Available'
        copy.save(update_fields=['status'])
        book = copy.book
        book.available_copies = book.copies.filter(status='Available').count()
        book.save(update_fields=['available_copies'])
        if reservation:
            reservation.held_copy = copy
            reservation.save(update_fields=['held_copy'])
            create_notification(
                user=reservation.user,
                title='Reserved Book Available',
                message=f'Good news! "{copy.book.title}" is now available. Please borrow it soon.',
                notification_type='reservation',
                link=f'/books/{copy.book.id}/',
                send_email=True
            )

    @staticmethod
    @transaction.atomic
    def release_hold(reservation, status):
        current = Reservation.objects.select_for_update().get(pk=reservation.pk)
        if current.status != 'Pending':
            return
        copy = current.held_copy
        current.status = status
        current.held_copy = None
        current.save(update_fields=['status', 'held_copy'])
        if copy:
            CirculationService.allocate_copy(copy)

    @staticmethod
    @transaction.atomic
    def renew_book(loan):
        if loan.status != 'Active':
            raise ValidationError("Only active, non-overdue loans can be renewed.")

        if loan.due_date < date.today():
            raise ValidationError("Overdue loans cannot be renewed. Please return the book and clear fines.")

        if (loan.fine_amount and loan.fine_amount > 0) or loan.user.total_fines > 0:
            raise ValidationError("Please clear outstanding fines before renewing.")

        if loan.renew_count >= CirculationService.MAX_RENEWS:
            raise ValidationError(f"Maximum renewal limit ({CirculationService.MAX_RENEWS}) reached.")

        if Reservation.objects.filter(
            book=loan.copy.book, status='Pending', expiry_date__gte=date.today()
        ).exclude(user=loan.user).exists():
            raise ValidationError("Cannot renew because another reader has reserved this book.")

        loan.due_date = loan.due_date + timedelta(days=CirculationService.MAX_RENEW_DAYS)
        loan.renew_count += 1
        loan.status = 'Active'
        loan.save()

        create_notification(
            user=loan.user,
            title='Book Renewed',
            message=f'Your book "{loan.copy.book.title}" was renewed ({loan.renew_count}/{CirculationService.MAX_RENEWS}). New due date: {loan.due_date}.',
            notification_type='general',
            link='/circulation/my-books/',
            send_email=False
        )

        return loan

    @staticmethod
    @transaction.atomic
    def reserve_book(user, book):
        if not book.copies.exists():
            raise ValidationError("Cannot reserve a book without copies.")
        existing = Reservation.objects.filter(
            user=user, book=book, status='Pending', expiry_date__gte=date.today()
        ).exists()
        if existing:
            raise ValidationError("You already have a pending reservation for this book.")

        if Loan.objects.filter(user=user, copy__book=book, status__in=['Active', 'Overdue']).exists():
            raise ValidationError("You are currently borrowing this book and cannot reserve it.")

        available = book.copies.filter(status='Available').exists()
        if available:
            raise ValidationError("This book is currently available. You can borrow it directly.")

        reservation = Reservation.objects.create(
            user=user,
            book=book,
            expiry_date=date.today() + timedelta(days=7),
            status='Pending'
        )

        create_notification(
            user=user,
            title='Book Reserved',
            message=f'You reserved "{book.title}". We will notify you when it becomes available.',
            notification_type='reservation',
            link='/dashboard/',
            send_email=False
        )

        return reservation