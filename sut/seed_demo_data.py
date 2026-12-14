# -*- coding: utf-8 -*-
"""
Idempotent seed script for Nhom N05 - DT02 (Online Library Management System).
Creates test accounts (Admin, Librarian, 3 Readers covering normal, overdue,
and unpaid-fine/reservation states) plus categories, authors, publishers,
10 books, physical copies, loans, reservations, and fines.
"""
import os
import sys
import shutil
from datetime import date, timedelta
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
import django  # noqa: E402
django.setup()

from users.models import CustomUser, Role  # noqa: E402
from books.models import Author, Publisher, Category, Book, BookCopy, BookReview  # noqa: E402
from circulation.models import Loan, Fine, Reservation  # noqa: E402


def upsert_user(username, email, password, role_name, first_name, last_name,
                borrowing_limit=3, total_fines=Decimal("0.00"),
                is_staff=False, is_superuser=False):
    role, _ = Role.objects.get_or_create(role_name=role_name)
    user, created = CustomUser.objects.get_or_create(
        username=username,
        defaults={
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
            "role": role,
            "borrowing_limit": borrowing_limit,
            "total_fines": total_fines,
            "membership_expiry": date.today() + timedelta(days=365),
            "phone": "0901234567",
            "address": "Dai hoc Thang Long, Ha Noi",
            "is_staff": is_staff,
            "is_superuser": is_superuser,
        },
    )
    user.email = email
    user.first_name = first_name
    user.last_name = last_name
    user.role = role
    user.borrowing_limit = borrowing_limit
    user.total_fines = total_fines
    user.is_staff = is_staff
    user.is_superuser = is_superuser
    user.set_password(password)
    user.save()
    return user


def main():
    # Clear existing circulation & catalog records for deterministic seed
    Fine.objects.all().delete()
    Reservation.objects.all().delete()
    Loan.objects.all().delete()
    BookReview.objects.all().delete()
    BookCopy.objects.all().delete()
    Book.objects.all().delete()

    # 1. Roles & Users
    admin = upsert_user(
        "admin", "admin@thuvien.local", "Admin@12345", "Admin",
        "Quản Trị", "Hệ Thống", borrowing_limit=10, is_staff=True, is_superuser=True
    )
    librarian = upsert_user(
        "thuthu", "thuthu@thuvien.local", "ThuThu@12345", "Librarian",
        "Nguyễn", "Thủ Thư", borrowing_limit=5, is_staff=True
    )
    reader1 = upsert_user(
        "docgia01", "docgia01@thuvien.local", "DocGia@12345", "Reader",
        "Trần", "Minh Quân", borrowing_limit=3, total_fines=Decimal("0.00")
    )
    reader2 = upsert_user(
        "docgia02", "docgia02@thuvien.local", "DocGia@12345", "Reader",
        "Lê", "Thu Hà", borrowing_limit=3, total_fines=Decimal("0.00")
    )
    reader3 = upsert_user(
        "docgia03", "docgia03@thuvien.local", "DocGia@12345", "Reader",
        "Phạm", "Hoàng Nam", borrowing_limit=3, total_fines=Decimal("25.00")
    )

    # 2. Categories, Authors, Publishers
    cats = {}
    for cname, cdesc in [
        ("Công nghệ phần mềm", "Sách kỹ thuật phần mềm, kiểm thử và kiến trúc hệ thống"),
        ("Khoa học dữ liệu & AI", "Sách trí tuệ nhân tạo, học máy và phân tích dữ liệu"),
        ("Mạng & An toàn thông tin", "Sách mạng máy tính, mật mã và bảo mật ứng dụng"),
        ("Kinh tế & Quản trị", "Sách quản lý dự án, khởi nghiệp và kinh tế số"),
    ]:
        cats[cname], _ = Category.objects.get_or_create(category_name=cname, defaults={"description": cdesc})

    authors = {}
    for aname, country in [
        ("Robert C. Martin", "USA"),
        ("Rex Black", "USA"),
        ("Martin Kleppmann", "UK"),
        ("Aurélien Géron", "France"),
        ("Andrew S. Tanenbaum", "Netherlands"),
    ]:
        authors[aname], _ = Author.objects.get_or_create(author_name=aname, defaults={"country": country})

    pub, _ = Publisher.objects.get_or_create(
        publisher_name="O'Reilly & Pearson Academic",
        defaults={"address": "Boston, MA", "email": "info@publisher.local", "phone": "02438889999"},
    )

    # 3. Books & Physical Copies
    books_spec = [
        ("Foundations of Software Testing ISTQB", "978-1473764798", "Rex Black", "Công nghệ phần mềm", 2023, 3, "A1-01"),
        ("Clean Code: A Handbook of Agile Software Craftsmanship", "978-0132350884", "Robert C. Martin", "Công nghệ phần mềm", 2020, 1, "A1-02"),
        ("Clean Architecture", "978-0134494166", "Robert C. Martin", "Công nghệ phần mềm", 2021, 2, "A1-03"),
        ("Designing Data-Intensive Applications", "978-1449373320", "Martin Kleppmann", "Khoa học dữ liệu & AI", 2022, 1, "B2-01"),
        ("Hands-On Machine Learning with Scikit-Learn", "978-1098125974", "Aurélien Géron", "Khoa học dữ liệu & AI", 2024, 2, "B2-02"),
        ("Computer Networks (6th Edition)", "978-0136764052", "Andrew S. Tanenbaum", "Mạng & An toàn thông tin", 2021, 2, "C3-01"),
        ("Agile Testing Condensed", "978-1999220518", "Rex Black", "Công nghệ phần mềm", 2023, 2, "A1-04"),
        ("Modern Operating Systems", "978-0133591620", "Andrew S. Tanenbaum", "Mạng & An toàn thông tin", 2020, 2, "C3-02"),
        ("The Clean Coder", "978-0137081073", "Robert C. Martin", "Kinh tế & Quản trị", 2019, 2, "D4-01"),
        ("Practical Test Design: Selection of Traditional and Automated Test Design", "978-1780174723", "Rex Black", "Công nghệ phần mềm", 2022, 2, "A1-05"),
    ]

    books = []
    bc_idx = 1
    for title, isbn, aname, cname, year, num_copies, shelf in books_spec:
        b = Book.objects.create(
            title=title,
            isbn=isbn,
            author=authors[aname],
            publisher=pub,
            category=cats[cname],
            publication_year=year,
            language="English",
            edition="1st",
            total_copies=num_copies,
            available_copies=num_copies,
            shelf_location=shelf,
            summary=f"Tài liệu chuyên khảo học thuật: {title}.",
            price=Decimal("250.00"),
            keywords=f"{title} {aname} {cname}",
        )
        for _ in range(num_copies):
            BookCopy.objects.create(book=b, barcode=f"BC-{bc_idx:04d}", status="Available")
            bc_idx += 1
        books.append(b)

    today = date.today()

    # 4. Scenario A: docgia01 currently borrows sole copy of "Clean Code" (books[1]),
    #    AND docgia03 has a Pending Reservation on "Clean Code" (tests renew-when-reserved & return-when-reserved!)
    clean_code_copy = books[1].copies.first()
    clean_code_copy.status = "Issued"
    clean_code_copy.save()
    books[1].available_copies = 0
    books[1].save()
    loan1 = Loan.objects.create(
        user=reader1,
        copy=clean_code_copy,
        due_date=today + timedelta(days=5),
        status="Active",
    )
    Loan.objects.filter(pk=loan1.pk).update(loan_date=today - timedelta(days=9))

    Reservation.objects.create(
        user=reader3,
        book=books[1],
        expiry_date=today + timedelta(days=7),
        status="Pending",
    )

    # 5. Scenario B: docgia02 holds an OVERDUE loan (4 days past due_date) on sole copy of DDIA (books[3])
    ddia_copy = books[3].copies.first()
    ddia_copy.status = "Issued"
    ddia_copy.save()
    books[3].available_copies = 0
    books[3].save()
    loan2 = Loan.objects.create(
        user=reader2,
        copy=ddia_copy,
        due_date=today - timedelta(days=4),
        status="Overdue",
    )
    Loan.objects.filter(pk=loan2.pk).update(loan_date=today - timedelta(days=18))

    # 6. Scenario C: docgia03 has a returned historical overdue loan with an Unpaid Fine of 25.00 (5 days * 5.00)
    hist_copy = books[0].copies.first()
    loan3 = Loan.objects.create(
        user=reader3,
        copy=hist_copy,
        due_date=today - timedelta(days=10),
        return_date=today - timedelta(days=5),
        status="Returned",
        fine_amount=Decimal("25.00"),
    )
    Loan.objects.filter(pk=loan3.pk).update(loan_date=today - timedelta(days=24))
    Fine.objects.create(
        loan=loan3,
        user=reader3,
        amount=Decimal("25.00"),
        paid_amount=Decimal("0.00"),
        status="Unpaid",
    )

    # 7. Sample Book Review
    BookReview.objects.create(
        book=books[0],
        user=reader1,
        rating=5,
        comment="Tài liệu nền tảng rất chuẩn cho môn Kiểm thử phần mềm INT1401!",
    )
    books[0].average_rating = Decimal("5.00")
    books[0].save()

    # Save a baseline SQLite snapshot for instant reset during testing
    base_dir = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(base_dir, "db.sqlite3"),
        os.path.join(base_dir, "db_baseline_seed.sqlite3"),
    )

    print("SEED SUCCESS:")
    print(f"  Users: {CustomUser.objects.count()} (admin, thuthu, docgia01, docgia02, docgia03)")
    print(f"  Books: {Book.objects.count()} | Physical Copies: {BookCopy.objects.count()}")
    print(f"  Loans: {Loan.objects.count()} | Reservations: {Reservation.objects.count()} | Unpaid Fines: {Fine.objects.count()}")


if __name__ == "__main__":
    main()
