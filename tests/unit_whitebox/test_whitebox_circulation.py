# -*- coding: utf-8 -*-
"""
White-Box Basis-Path Unit Test Suite (WB-01 -> WB-24)
Target modules:
  1. circulation.services.CirculationService (borrow_book, return_book, renew_book, reserve_book)
  2. books.views (_update_average_rating, add_review, delete_review)
Measured with pytest-cov (--cov-branch) to reports/do_phu/
"""
from datetime import date, timedelta
from decimal import Decimal
import pytest
from django.core.exceptions import ValidationError
from django.test import Client
from django.urls import reverse

from users.models import CustomUser, Role
from books.models import Author, Publisher, Category, Book, BookCopy, BookReview
from books.views import _update_average_rating
from circulation.models import Loan, Fine, Reservation
from circulation.services import CirculationService


@pytest.fixture
def library_env(db):
    reader_role, _ = Role.objects.get_or_create(role_name="Reader")
    lib_role, _ = Role.objects.get_or_create(role_name="Librarian")

    user_a = CustomUser.objects.create_user(
        username="wb_reader_a",
        email="wb_a@thuvien.local",
        password="Password@123",
        first_name="Reader",
        last_name="A",
        role=reader_role,
        borrowing_limit=2,
        total_fines=Decimal("0.00"),
    )
    user_b = CustomUser.objects.create_user(
        username="wb_reader_b",
        email="wb_b@thuvien.local",
        password="Password@123",
        first_name="Reader",
        last_name="B",
        role=reader_role,
        borrowing_limit=2,
        total_fines=Decimal("0.00"),
    )
    librarian = CustomUser.objects.create_user(
        username="wb_librarian",
        email="wb_lib@thuvien.local",
        password="Password@123",
        first_name="Staff",
        last_name="Lib",
        role=lib_role,
    )

    author = Author.objects.create(author_name="Rex Black", country="USA")
    pub = Publisher.objects.create(publisher_name="Academic Press")
    cat = Category.objects.create(category_name="Software Testing")

    books = []
    copies = []
    for idx in range(1, 5):
        b = Book.objects.create(
            title=f"Testing Book {idx}",
            isbn=f"978-000000000{idx}",
            author=author,
            publisher=pub,
            category=cat,
            total_copies=1,
            available_copies=1,
        )
        c = BookCopy.objects.create(book=b, barcode=f"WB-BC-0{idx}", status="Available")
        books.append(b)
        copies.append(c)

    return {
        "user_a": user_a,
        "user_b": user_b,
        "librarian": librarian,
        "books": books,
        "copies": copies,
    }


# ============================================================================
# FUNCTION 1: CirculationService.borrow_book(user, copy) — V(G) = 4
# ============================================================================

def test_wb01_borrow_rejects_non_available_copy(library_env):
    copy = library_env["copies"][0]
    copy.status = "Issued"
    copy.save()
    with pytest.raises(ValidationError, match="not available"):
        CirculationService.borrow_book(library_env["user_a"], copy)


def test_wb02_borrow_rejects_user_with_outstanding_fines(library_env):
    user = library_env["user_a"]
    user.total_fines = Decimal("10.00")
    user.save()
    with pytest.raises(ValidationError, match="outstanding fines"):
        CirculationService.borrow_book(user, library_env["copies"][0])


def test_wb03_borrow_rejects_when_borrowing_limit_reached(library_env):
    user = library_env["user_a"]  # borrowing_limit = 2
    CirculationService.borrow_book(user, library_env["copies"][0])
    CirculationService.borrow_book(user, library_env["copies"][1])
    with pytest.raises(ValidationError, match="borrowing limit"):
        CirculationService.borrow_book(user, library_env["copies"][2])


def test_wb04_borrow_valid_creates_active_loan_and_decrements_copies(library_env):
    user = library_env["user_a"]
    copy = library_env["copies"][0]
    loan = CirculationService.borrow_book(user, copy)
    copy.refresh_from_db()
    copy.book.refresh_from_db()
    assert loan.status == "Active"
    assert loan.due_date == date.today() + timedelta(days=CirculationService.MAX_BORROW_DAYS)
    assert copy.status == "Issued"
    assert copy.book.available_copies == 0


# ============================================================================
# FUNCTION 2: CirculationService.return_book(loan) — V(G) = 5
# ============================================================================

def test_wb05_return_rejects_already_returned_loan(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    CirculationService.return_book(loan)
    with pytest.raises(ValidationError, match="already returned"):
        CirculationService.return_book(loan)


def test_wb06_return_on_exact_due_date_charges_zero_fine(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    loan.due_date = date.today()
    loan.save()
    returned_loan, fine = CirculationService.return_book(loan)
    assert returned_loan.status == "Returned"
    assert fine == Decimal("0.00")
    assert Fine.objects.filter(loan=loan).count() == 0


def test_wb07_return_before_due_date_no_waiters(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    returned_loan, fine = CirculationService.return_book(loan)
    assert returned_loan.status == "Returned"
    assert fine == Decimal("0.00")
    loan.copy.refresh_from_db()
    assert loan.copy.status == "Available"


def test_wb08_return_overdue_calculates_fine_and_updates_user_debt(library_env):
    user = library_env["user_a"]
    loan = CirculationService.borrow_book(user, library_env["copies"][0])
    loan.due_date = date.today() - timedelta(days=3)
    loan.save()
    returned_loan, fine = CirculationService.return_book(loan)
    user.refresh_from_db()
    assert fine == Decimal("15.00")
    assert returned_loan.fine_amount == Decimal("15.00")
    assert user.total_fines == Decimal("15.00")
    assert Fine.objects.filter(loan=loan, status="Unpaid", amount=Decimal("15.00")).exists()


def test_wb09_return_notifies_pending_reservation_holders(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    Reservation.objects.create(
        user=library_env["user_b"],
        book=library_env["books"][0],
        expiry_date=date.today() + timedelta(days=7),
        status="Pending",
    )
    returned_loan, _ = CirculationService.return_book(loan)
    assert returned_loan.status == "Returned"
    assert library_env["user_b"].notifications.filter(notification_type="reservation").exists()


# ============================================================================
# FUNCTION 3: CirculationService.renew_book(loan) — V(G) = 6
# ============================================================================

def test_wb10_renew_rejects_returned_or_lost_loan(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    CirculationService.return_book(loan)
    with pytest.raises(ValidationError):
        CirculationService.renew_book(loan)


def test_wb11_renew_rejects_loan_with_existing_fine_amount(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    loan.fine_amount = Decimal("5.00")
    loan.save()
    with pytest.raises(ValidationError, match="fine"):
        CirculationService.renew_book(loan)


def test_wb12_renew_rejects_overdue_loan(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    loan.status = "Overdue"
    loan.due_date = date.today() - timedelta(days=2)
    loan.save()
    with pytest.raises(ValidationError):
        CirculationService.renew_book(loan)


def test_wb13_renew_rejects_when_pending_reservation_exists(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    Reservation.objects.create(
        user=library_env["user_b"],
        book=library_env["books"][0],
        expiry_date=date.today() + timedelta(days=7),
        status="Pending",
    )
    with pytest.raises(ValidationError):
        CirculationService.renew_book(loan)


def test_wb14_renew_enforces_max_renews_boundary(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    orig_due = loan.due_date
    CirculationService.renew_book(loan)
    CirculationService.renew_book(loan)
    loan.refresh_from_db()
    assert loan.due_date == orig_due + timedelta(days=2 * CirculationService.MAX_RENEW_DAYS)
    with pytest.raises(ValidationError):
        CirculationService.renew_book(loan)


def test_wb15_renew_valid_active_loan_extends_due_date_by_7_days(library_env):
    loan = CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    old_due = loan.due_date
    renewed = CirculationService.renew_book(loan)
    assert renewed.due_date == old_due + timedelta(days=7)
    assert renewed.status == "Active"


# ============================================================================
# FUNCTION 4: CirculationService.reserve_book(user, book) — V(G) = 4
# ============================================================================

def test_wb16_reserve_rejects_when_copy_is_available(library_env):
    with pytest.raises(ValidationError, match="currently available"):
        CirculationService.reserve_book(library_env["user_b"], library_env["books"][0])


def test_wb17_reserve_rejects_duplicate_pending_reservation(library_env):
    CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    CirculationService.reserve_book(library_env["user_b"], library_env["books"][0])
    with pytest.raises(ValidationError, match="already have a pending reservation"):
        CirculationService.reserve_book(library_env["user_b"], library_env["books"][0])


def test_wb18_reserve_rejects_current_borrower_reserving_own_book(library_env):
    CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    with pytest.raises(ValidationError):
        CirculationService.reserve_book(library_env["user_a"], library_env["books"][0])


def test_wb19_reserve_valid_unavailable_book_creates_pending_record(library_env):
    CirculationService.borrow_book(library_env["user_a"], library_env["copies"][0])
    res = CirculationService.reserve_book(library_env["user_b"], library_env["books"][0])
    assert res.status == "Pending"
    assert res.expiry_date == date.today() + timedelta(days=7)


# ============================================================================
# FUNCTION 5: Book Review & Average Rating Boundary Logic — V(G) = 5
# ============================================================================

def test_wb20_average_rating_zero_when_no_reviews(library_env):
    book = library_env["books"][0]
    _update_average_rating(book)
    book.refresh_from_db()
    assert float(book.average_rating) == 0.00


def test_wb21_add_review_rejects_below_min_boundary_0(library_env):
    client = Client()
    client.force_login(library_env["user_a"])
    book = library_env["books"][0]
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "0", "comment": "Invalid low"})
    assert BookReview.objects.filter(book=book).count() == 0


def test_wb22_add_review_rejects_above_max_boundary_6_and_non_numeric(library_env):
    client = Client()
    client.force_login(library_env["user_a"])
    book = library_env["books"][0]
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "6", "comment": "Invalid high"})
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "abc", "comment": "Invalid str"})
    assert BookReview.objects.filter(book=book).count() == 0


def test_wb23_add_review_valid_boundaries_1_and_5_computes_exact_mean(library_env):
    client = Client()
    book = library_env["books"][0]
    client.force_login(library_env["user_a"])
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "1", "comment": "Min valid"})
    client.force_login(library_env["user_b"])
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "5", "comment": "Max valid"})
    book.refresh_from_db()
    assert float(book.average_rating) == 3.00


def test_wb24_update_and_delete_existing_review_recomputes_rating(library_env):
    client = Client()
    book = library_env["books"][0]
    client.force_login(library_env["user_a"])
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "4", "comment": "Initial"})
    client.post(reverse("books:add_review", args=[book.id]), {"rating": "5", "comment": "Updated"})
    rev = BookReview.objects.get(book=book, user=library_env["user_a"])
    assert rev.rating == 5
    client.post(reverse("books:delete_review", args=[rev.id]))
    book.refresh_from_db()
    assert float(book.average_rating) == 0.00
