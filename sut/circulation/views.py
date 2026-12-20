from decimal import Decimal
from django import forms
from django.db import transaction
from users.models import CustomUser
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.http import require_POST
from books.models import Book, BookCopy
from .models import Loan, Reservation, Fine
from .services import CirculationService
from users.decorators import role_required
from django.http import JsonResponse

@login_required
@role_required('Reader')
@require_POST
def borrow_book(request, copy_id):
    copy = get_object_or_404(BookCopy, id=copy_id)

    try:
        loan = CirculationService.borrow_book(request.user, copy)

        # If request is AJAX
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'message': f"Successfully borrowed '{copy.book.title}'.",
                'due_date': str(loan.due_date)
            })

        messages.success(request, f"Successfully borrowed '{copy.book.title}'.")
        return redirect('books:book_detail', book_id=copy.book.id)

    except Exception as e:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': False,
                'message': str(e)
            }, status=400)

        messages.error(request, str(e))
        return redirect('books:book_detail', book_id=copy.book.id)


@login_required
@role_required('Reader')
@require_POST
def return_book(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id, user=request.user)
    try:
        loan, fine = CirculationService.return_book(loan)
        if fine > 0:
            messages.warning(request, f"Book returned. Fine of ₹{fine} applied.")
        else:
            messages.success(request, "Book returned successfully.")
    except Exception as e:
        messages.error(request, str(e))
    return redirect('circulation:my_books')


@login_required
@role_required('Reader')
@require_POST
def renew_book(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id, user=request.user)
    try:
        CirculationService.renew_book(loan)
        messages.success(request, f"Book renewed successfully. New due date: {loan.due_date}")
    except Exception as e:
        messages.error(request, str(e))
    return redirect('circulation:my_books')


@login_required
@role_required('Reader')
@require_POST
def reserve_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    try:
        CirculationService.reserve_book(request.user, book)
        messages.success(request, f"Successfully reserved '{book.title}'.")
    except Exception as e:
        messages.error(request, str(e))
    return redirect('books:book_detail', book_id=book.id)


@login_required
@role_required('Reader')
@require_POST
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(
        Reservation, id=reservation_id, user=request.user, status='Pending'
    )
    CirculationService.release_hold(reservation, 'Cancelled')
    messages.success(request, f"Reservation for '{reservation.book.title}' cancelled.")
    return redirect('dashboard')


@login_required
@role_required('Reader')
def my_books(request):
    loans = Loan.objects.filter(user=request.user).select_related('copy__book').order_by('-loan_date')
    return render(request, 'circulation/my_books.html', {'loans': loans})


@login_required
@role_required('Reader')
@transaction.atomic
def pay_fine(request, fine_id):
    fine = get_object_or_404(Fine.objects.select_for_update(), id=fine_id, user=request.user)
    remaining = fine.amount - fine.paid_amount
    if remaining <= 0 or fine.status == 'Paid':
        return redirect('circulation:my_books')
    error = None
    if request.method == 'POST':
        field = forms.DecimalField(min_value=Decimal('0.01'), max_value=remaining,
                                   max_digits=10, decimal_places=2)
        try:
            amount = field.clean(request.POST.get('amount', remaining))
        except forms.ValidationError as exc:
            error = exc.messages[0]
        else:
            fine.paid_amount += amount
            fine.status = 'Paid' if amount == remaining else 'Partially Paid'
            fine.payment_date = timezone.now().date()
            fine.save()
            user = CustomUser.objects.select_for_update().get(pk=request.user.pk)
            user.total_fines = max(user.total_fines - amount, 0)
            user.save(update_fields=['total_fines'])
            messages.success(request, "Fine paid successfully!" if fine.status == "Paid" else "Partial payment recorded.")
            return redirect('circulation:my_books')

    return render(request, 'circulation/pay_fine.html', {
        'fine': fine, 'remaining': remaining, 'error': error,
    })
