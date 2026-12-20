# -*- coding: utf-8 -*-
"""Môi trường dữ liệu dùng chung cho bộ ca kiểm thử bổ sung TC-65..TC-128."""
from datetime import date, timedelta
from decimal import Decimal
import pytest
from django.test import Client

from users.models import Role, CustomUser, Notification
from books.models import Author, Publisher, Category, Book, BookCopy, DigitalResource
from circulation.models import Loan, Reservation, Fine

def _c():
    return Client(raise_request_exception=False)


@pytest.fixture
def roles(db):
    return {n: Role.objects.get_or_create(role_name=n)[0] for n in ('Reader', 'Librarian', 'Admin')}


@pytest.fixture
def users(roles):
    mk = lambda u, r, **kw: CustomUser.objects.create_user(
        username=u, email=f'{u}@thuvien.local', password='Password@123',
        first_name=u.title(), role=roles[r], **kw)
    d = {'r1': mk('docgia01', 'Reader', borrowing_limit=3),
         'r2': mk('docgia02', 'Reader', borrowing_limit=3),
         'lib': mk('thuthu01', 'Librarian'),
         'admin': mk('quantri01', 'Admin')}
    d['staff'] = CustomUser.objects.create_user(
        username='superuser01', email='su@thuvien.local', password='Password@123',
        role=roles['Admin'], is_staff=True, is_superuser=True)
    for u in d.values():          # đọc lại từ CSDL để các trường Decimal đúng kiểu như khi chạy thật
        u.refresh_from_db()
    return d


@pytest.fixture
def catalog(db):
    a = Author.objects.create(author_name='Nguyen Nhat Anh')
    p = Publisher.objects.create(publisher_name='NXB Tre')
    c = Category.objects.create(category_name='Cong nghe phan mem')
    books = []
    for i in range(9):
        b = Book.objects.create(title=f'Clean Code {i}' if i < 3 else f'Sach so {i}',
                                isbn=f'97860412345{i:02d}', author=a, publisher=p, category=c,
                                total_copies=1, available_copies=1)
        BookCopy.objects.create(book=b, barcode=f'{b.id}-001', status='Available')
        books.append(b)
    return {'author': a, 'publisher': p, 'category': c, 'books': books}


@pytest.fixture
def cli():
    return _c()


@pytest.fixture
def as_reader(users):
    c = _c(); c.force_login(users['r1']); return c


@pytest.fixture
def as_reader2(users):
    c = _c(); c.force_login(users['r2']); return c


@pytest.fixture
def as_lib(users):
    c = _c(); c.force_login(users['lib']); return c


@pytest.fixture
def loan_factory(users, catalog):
    def _mk(user=None, days_due=7, status='Active', renews=0, book=None):
        # đọc lại từ CSDL: khi chạy thật, loan.user luôn được nạp mới nên total_fines không bị cũ
        user = CustomUser.objects.get(pk=(user or users['r1']).pk)
        book = book or catalog['books'][0]
        copy = book.copies.filter(status='Available').first() or \
            BookCopy.objects.create(book=book, barcode=f'{book.id}-x{Loan.objects.count()}', status='Available')
        loan = Loan.objects.create(user=user, copy=copy, status=status,
                                   due_date=date.today() + timedelta(days=days_due), renew_count=renews)
        copy.status = 'Issued'; copy.save()
        book.available_copies = book.copies.filter(status='Available').count(); book.save()
        return loan
    return _mk
