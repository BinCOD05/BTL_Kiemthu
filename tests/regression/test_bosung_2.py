# -*- coding: utf-8 -*-
"""Chạy ca kiểm thử bổ sung TC-96..TC-128."""
import time
from datetime import date, timedelta
from decimal import Decimal
import pytest
from django.core import mail
from django.core.exceptions import ValidationError
from django.core.management import call_command
from users.models import CustomUser, Notification
from books.models import Author, Book, BookCopy, Category, Publisher, DigitalResource
from circulation.models import Loan, Fine, Reservation
from circulation.services import CirculationService

pytestmark = pytest.mark.django_db


def _form_sach(catalog, **kw):
    d = {'title': 'Sach kiem thu', 'isbn': '9786049999999', 'author': catalog['author'].id,
         'category': catalog['category'].id, 'publisher': catalog['publisher'].id,
         'publication_year': 2024, 'language': 'Vietnamese', 'total_copies': 2, 'summary': 'x'}
    d.update(kw)
    return d


# ---------- Cụm 06: biểu mẫu quản trị sách ----------
def test_tc96_isbn_trung(as_lib, catalog, django_db_reset_sequences):
    truoc = Book.objects.count()
    r = as_lib.post('/books/add/', _form_sach(catalog, isbn=catalog['books'][0].isbn))
    assert r.status_code == 200 and 'isbn' in r.context['form'].errors
    assert Book.objects.count() == truoc


def test_tc97_so_ban_sao_khong_phai_so(as_lib, catalog):
    truoc = Book.objects.count()
    r = as_lib.post('/books/add/', _form_sach(catalog, total_copies='abc'))
    assert r.status_code != 500, 'Số bản sao không phải số làm sập trang'
    assert Book.objects.count() == truoc


def test_tc98_bien_so_ban_sao(as_lib, catalog):
    ket = {}
    for v in (0, -3):
        truoc = Book.objects.count()
        r = as_lib.post('/books/add/', _form_sach(catalog, total_copies=v, isbn=f'978604000{abs(v)}'))
        b = Book.objects.order_by('-id').first()
        ket[v] = (r.status_code, Book.objects.count() - truoc,
                  b.copies.count() if Book.objects.count() > truoc else None)
    assert ket[0][0] == ket[-3][0] == 200
    assert ket[0][1] == 0 and ket[-3][1] == 0, 'Hệ thống nhận giá trị số bản sao < 1'


def test_tc99_thieu_tieu_de(as_lib, catalog):
    truoc = Book.objects.count()
    r = as_lib.post('/books/add/', _form_sach(catalog, title=''))
    assert r.status_code == 200 and 'title' in r.context['form'].errors
    assert Book.objects.count() == truoc, 'Tạo được đầu sách không có tiêu đề'


def test_tc100_sua_so_ban_sao(as_lib, catalog):
    b = catalog['books'][0]
    BookCopy.objects.create(book=b, barcode=f'{b.id}-002', status='Available')
    b.total_copies = 2; b.save()
    as_lib.post(f'/books/{b.id}/edit/', _form_sach(catalog, title=b.title, isbn=b.isbn, total_copies=4))
    b.refresh_from_db()
    assert b.total_copies == 4 and b.copies.count() == 4, \
        'Giá trị số bản sao nhập ở biểu mẫu sửa không được áp dụng'


def test_tc101_xoa_sach_dang_cho_muon(as_lib, users, loan_factory):
    loan = loan_factory(days_due=-4)
    CirculationService.return_book(loan)
    loan2 = loan_factory(book=loan.copy.book)
    b = loan2.copy.book
    so_phieu, so_phat = Loan.objects.filter(copy__book=b).count(), Fine.objects.count()
    r = as_lib.post(f'/books/{b.id}/delete/')
    assert Loan.objects.filter(copy__book_id=b.id).count() == so_phieu, 'Xóa sách cuốn theo lịch sử mượn'


def test_tc102_xoa_tac_gia(as_lib, catalog):
    a = catalog['author']; ids = [b.id for b in catalog['books'][:2]]
    r = as_lib.post(f'/books/authors/{a.id}/delete/')
    con = Book.objects.filter(id__in=ids)
    assert con.count() == 2 and all(b.author is None for b in con)


# ---------- Cụm 06: hồ sơ độc giả ----------
def test_tc103_tao_ho_so_doc_gia(as_lib, roles):
    r = as_lib.post('/readers/create/', {
        'username': 'reader_new', 'first_name': 'Nguoi', 'last_name': 'Moi',
        'email': 'reader_new@example.com', 'phone': '0901112223',
        'password1': 'MatKhau@2026', 'password2': 'MatKhau@2026'})
    u = CustomUser.objects.filter(username='reader_new').first()
    assert u and u.role.role_name == 'Reader' and u.borrowing_limit == 5


def test_tc104_tao_doc_gia_trung_email(as_lib, users):
    truoc = CustomUser.objects.count()
    r = as_lib.post('/readers/create/', {
        'username': 'reader_trung', 'first_name': 'Trung', 'last_name': 'Email',
        'email': users['r1'].email, 'phone': '0901112224',
        'password1': 'MatKhau@2026', 'password2': 'MatKhau@2026'})
    assert r.status_code != 500 and CustomUser.objects.count() == truoc


def test_tc105_xoa_doc_gia_dang_muon(as_lib, users, loan_factory):
    loan = loan_factory(days_due=-4)
    CirculationService.return_book(loan)
    loan2 = loan_factory()
    r = as_lib.post(f'/readers/{users["r1"].id}/delete/')
    assert CustomUser.objects.filter(id=users['r1'].id).exists(), 'Xóa được độc giả đang giữ sách'


def test_tc106_khoa_tai_khoan(as_lib, users, loan_factory):
    loan = loan_factory()
    as_lib.post(f'/readers/{users["r1"].id}/edit/', {
        'first_name': 'Docgia', 'last_name': '01', 'email': users['r1'].email,
        'phone': '0900000001', 'borrowing_limit': 3})
    users['r1'].refresh_from_db(); loan.refresh_from_db()
    from django.test import Client
    dang_nhap = Client().login(username=users['r1'].username, password='Password@123')
    ct = as_lib.get(f'/readers/{users["r1"].id}/')
    hien = ct.status_code == 200 and str(loan.copy.book.title) in ct.content.decode('utf-8', 'replace')
    assert users['r1'].is_active is False and dang_nhap is False
    assert hien, 'Màn hình nhân viên không còn hiển thị phiếu mượn của tài khoản bị khóa'


def test_tc107_the_het_han_van_muon_duoc(as_reader, users, catalog):
    u = users['r1']; u.membership_expiry = date.today() - timedelta(days=30); u.save()
    copy = catalog['books'][0].copies.first()
    r = as_reader.post(f'/circulation/borrow/{copy.id}/')
    copy.refresh_from_db()
    assert Loan.objects.filter(user=u).count() == 0, 'Thẻ thành viên hết hạn vẫn mượn được sách'


def test_tc108_dashboard_doc_gia_dem_qua_han(as_reader, users, loan_factory, catalog):
    loan_factory(days_due=-3, status='Overdue', book=catalog['books'][0])
    loan_factory(days_due=-1, status='Active', book=catalog['books'][1])
    r = as_reader.get('/dashboard/')
    dem = r.context['overdue_count']
    assert r.status_code == 200 and dem == 2


# ---------- Cụm 05: gia hạn và đặt trước ----------
def test_tc109_gia_han_hai_lan(as_reader, loan_factory):
    loan = loan_factory(days_due=10)
    ban_dau = loan.due_date
    as_reader.post(f'/circulation/renew/{loan.id}/')
    as_reader.post(f'/circulation/renew/{loan.id}/')
    loan.refresh_from_db()
    assert (loan.due_date - ban_dau).days == 14 and loan.renew_count == 2


def test_tc110_tu_dat_truoc_roi_gia_han(as_reader, users, loan_factory):
    loan = loan_factory(days_due=10)
    Reservation.objects.create(user=users['r1'], book=loan.copy.book, status='Pending',
                               expiry_date=date.today() + timedelta(days=7))
    ban_dau = loan.due_date
    r = as_reader.post(f'/circulation/renew/{loan.id}/', follow=True)
    loan.refresh_from_db()
    tb = [m.message for m in r.context['messages']] if r.context and 'messages' in r.context else []
    assert loan.due_date != ban_dau, 'Yêu cầu đặt trước của chính người mượn chặn họ gia hạn'


def test_tc111_dat_truoc_khi_con_ban_hong(as_reader2, users, catalog, loan_factory):
    b = catalog['books'][0]
    BookCopy.objects.create(book=b, barcode=f'{b.id}-002', status='Damaged')
    loan_factory(user=users['r1'], book=b)
    b.refresh_from_db()
    r = as_reader2.post(f'/circulation/reserve/{b.id}/')
    rs = Reservation.objects.filter(user=users['r2'], book=b).first()
    assert rs and rs.status == 'Pending' and rs.expiry_date == date.today() + timedelta(days=7)


def test_tc112_dat_truoc_sach_khong_co_ban_sao(as_reader, catalog):
    b = Book.objects.create(title='Sach khong ban sao', isbn='9786040000111',
                            total_copies=0, available_copies=0)
    r = as_reader.post(f'/circulation/reserve/{b.id}/')
    rs = Reservation.objects.filter(book=b).first()
    assert rs is None, 'Đặt trước được cuốn sách không có bản sao nào'


def test_tc113_huy_yeu_cau_khong_pending(as_reader, users, catalog):
    rs = Reservation.objects.create(user=users['r1'], book=catalog['books'][0], status='Cancelled',
                                    expiry_date=date.today() + timedelta(days=7))
    r = as_reader.post(f'/circulation/reservation/{rs.id}/cancel/')
    rs.refresh_from_db()
    assert r.status_code == 404 and rs.status == 'Cancelled'


def test_tc114_huy_yeu_cau_nguoi_khac(as_reader, users, catalog):
    rs = Reservation.objects.create(user=users['r2'], book=catalog['books'][0], status='Pending',
                                    expiry_date=date.today() + timedelta(days=7))
    r = as_reader.post(f'/circulation/reservation/{rs.id}/cancel/')
    rs.refresh_from_db()
    assert r.status_code == 404 and rs.status == 'Pending'


def test_tc115_lenh_het_han_dat_truoc(users, catalog, capsys):
    for i, d in enumerate((-3, -1)):
        Reservation.objects.create(user=users['r1'], book=catalog['books'][i], status='Pending',
                                   expiry_date=date.today() + timedelta(days=d))
    con = Reservation.objects.create(user=users['r2'], book=catalog['books'][2], status='Pending',
                                     expiry_date=date.today() + timedelta(days=5))
    call_command('expire_reservations')
    ra = capsys.readouterr().out.strip()
    het = Reservation.objects.filter(status='Expired').count()
    con.refresh_from_db()
    tb = Notification.objects.filter(title='Reservation Expired').count()
    assert het == 2 and con.status == 'Pending' and tb == 2
    assert 'Expired 2 reservation(s)' in ra


def test_tc116_bien_het_han_dung_hom_nay(users, catalog):
    rs = Reservation.objects.create(user=users['r1'], book=catalog['books'][0], status='Pending',
                                    expiry_date=date.today())
    call_command('expire_reservations')
    rs.refresh_from_db()
    assert rs.status == 'Pending'


def test_tc117_yeu_cau_qua_han_van_chan_gia_han(as_reader, users, loan_factory):
    loan = loan_factory(days_due=10)
    Reservation.objects.create(user=users['r2'], book=loan.copy.book, status='Pending',
                               expiry_date=date.today() - timedelta(days=10))
    ban_dau = loan.due_date
    as_reader.post(f'/circulation/renew/{loan.id}/')
    loan.refresh_from_db()
    assert loan.due_date != ban_dau, 'Yêu cầu đặt trước đã hết hiệu lực vẫn chặn gia hạn'


def test_tc118_chay_lenh_lan_hai(users, catalog, capsys):
    Reservation.objects.create(user=users['r1'], book=catalog['books'][0], status='Pending',
                               expiry_date=date.today() - timedelta(days=3))
    call_command('expire_reservations')
    ra1 = capsys.readouterr().out.strip()
    sau_lan_1 = Notification.objects.filter(title='Reservation Expired').count()
    call_command('expire_reservations')
    ra2 = capsys.readouterr().out.strip()
    sau_lan_2 = Notification.objects.filter(title='Reservation Expired').count()
    assert sau_lan_1 == sau_lan_2 == 1 and 'Expired 0 reservation(s)' in ra2


def test_tc119_quan_ly_the_loai(as_lib, catalog):
    r1 = as_lib.post('/books/categories/add/', {'category_name': 'Kiem thu phan mem', 'description': 'x'})
    c = Category.objects.filter(category_name='Kiem thu phan mem').first()
    b = catalog['books'][0]; b.category = c; b.save()
    as_lib.post(f'/books/categories/{c.id}/edit/', {'category_name': 'Kiem thu & QA', 'description': 'x'})
    c.refresh_from_db()
    ten_sau_sua = c.category_name
    as_lib.post(f'/books/categories/{c.id}/delete/')
    b.refresh_from_db()
    assert ten_sau_sua == 'Kiem thu & QA'
    assert not Category.objects.filter(id=c.id).exists()
    assert Book.objects.filter(id=b.id).exists() and b.category is None


def test_tc120_lenh_nhac_han(users, loan_factory, catalog):
    loan_factory(user=users['r1'], days_due=1, book=catalog['books'][0])
    loan_factory(user=users['r2'], days_due=5, book=catalog['books'][1])
    qua_han = loan_factory(user=users['r2'], days_due=-5, book=catalog['books'][2])
    call_command('send_due_reminders')
    n1 = Notification.objects.filter(user=users['r1'], notification_type='due_soon').count()
    n2 = Notification.objects.filter(user=users['r2'], notification_type='due_soon').count()
    qua_han.refresh_from_db()
    assert n1 == 1 and n2 == 0
    assert qua_han.status == 'Overdue', 'Không tiến trình nào đánh dấu phiếu mượn đã quá hạn'


def test_tc121_quan_ly_nha_xuat_ban(as_lib, catalog):
    r1 = as_lib.post('/books/publishers/add/', {'publisher_name': 'NXB Kim Dong',
                                                'address': 'Ha Noi', 'phone': '0243', 'email': 'a@b.c'})
    p = Publisher.objects.filter(publisher_name='NXB Kim Dong').first()
    b = catalog['books'][0]; b.publisher = p; b.save()
    as_lib.post(f'/books/publishers/{p.id}/edit/', {'publisher_name': 'NXB Kim Dong',
                                                    'address': 'TP HCM', 'phone': '0283', 'email': 'a@b.c'})
    p.refresh_from_db(); dia_chi = p.address
    as_lib.post(f'/books/publishers/{p.id}/delete/')
    b.refresh_from_db()
    assert dia_chi == 'TP HCM'
    assert not Publisher.objects.filter(id=p.id).exists()
    assert Book.objects.filter(id=b.id).exists() and b.publisher is None


def test_tc38_fifo(users, loan_factory):
    loan = loan_factory()
    first = CirculationService.reserve_book(users['r2'], loan.copy.book)
    CirculationService.return_book(loan)
    loan.copy.refresh_from_db()
    assert loan.copy.status == 'Reserved'
    with pytest.raises(ValidationError):
        CirculationService.borrow_book(users['r1'], loan.copy)
    CirculationService.borrow_book(users['r2'], loan.copy)
    first.refresh_from_db()
    assert first.status == 'Fulfilled' and first.held_copy is None


def test_tc122_tra_sach_khi_nhieu_nguoi_dat_truoc(users, roles, catalog, loan_factory):
    b = catalog['books'][0]
    loan = loan_factory(user=users['r1'], book=b)
    doc_gia = [users['r2']]
    for i in (3, 4):
        doc_gia.append(CustomUser.objects.create_user(
            username=f'docgia0{i}', email=f'docgia0{i}@thuvien.local',
            password='Password@123', role=roles['Reader']))
    for u in doc_gia:
        Reservation.objects.create(user=u, book=b, status='Pending',
                                   expiry_date=date.today() + timedelta(days=7))
    CirculationService.return_book(loan)
    nhan = [Notification.objects.filter(user=u, title='Reserved Book Available').count() for u in doc_gia]
    loan.copy.refresh_from_db()
    assert nhan == [1, 0, 0], 'Mọi độc giả đặt trước cùng nhận thông báo, không giữ chỗ theo thứ tự'

    queue = list(Reservation.objects.filter(book=b).order_by('pk'))
    for current, following in zip(queue, queue[1:]):
        CirculationService.release_hold(current, 'Cancelled')
        following.refresh_from_db()
        assert following.held_copy == loan.copy
    CirculationService.release_hold(queue[-1], 'Expired')
    loan.copy.refresh_from_db()
    assert loan.copy.status == 'Available'


def test_tc123_them_va_sua_tac_gia(as_lib, catalog):
    r1 = as_lib.post('/books/authors/add/', {'author_name': 'Nguyen Van A',
                                             'biography': 'x', 'country': 'Viet Nam'})
    a = Author.objects.filter(author_name='Nguyen Van A').first()
    b = catalog['books'][0]; b.author = a; b.save()
    as_lib.post(f'/books/authors/{a.id}/edit/', {'author_name': 'Nguyen Van An',
                                                 'biography': 'x', 'country': 'Viet Nam'})
    a.refresh_from_db(); b.refresh_from_db()
    ds = as_lib.get('/books/authors/')
    assert a.author_name == 'Nguyen Van An' and b.author.author_name == 'Nguyen Van An'


def test_tc124_no_phat_tu_phieu_khac(as_reader, users, loan_factory, catalog):
    cu = loan_factory(days_due=-2, book=catalog['books'][1])
    CirculationService.return_book(cu)
    loan = loan_factory(days_due=10, book=catalog['books'][0])
    ban_dau = loan.due_date
    users['r1'].refresh_from_db()
    r = as_reader.post(f'/circulation/renew/{loan.id}/', follow=True)
    loan.refresh_from_db()
    assert loan.due_date == ban_dau


def test_tc125_gia_han_sau_khi_huy_dat_truoc(as_reader, as_reader2, users, loan_factory):
    loan = loan_factory(days_due=10)
    rs = Reservation.objects.create(user=users['r2'], book=loan.copy.book, status='Pending',
                                    expiry_date=date.today() + timedelta(days=7))
    ban_dau = loan.due_date
    as_reader.post(f'/circulation/renew/{loan.id}/')
    loan.refresh_from_db(); lan_1 = loan.due_date
    as_reader2.post(f'/circulation/reservation/{rs.id}/cancel/')
    as_reader.post(f'/circulation/renew/{loan.id}/')
    loan.refresh_from_db()
    assert lan_1 == ban_dau and (loan.due_date - ban_dau).days == 7


def test_tc126_giao_dich_muon_cuon_nguoc(users, catalog, monkeypatch):
    copy = catalog['books'][0].copies.first()
    b = catalog['books'][0]
    truoc = (Loan.objects.count(), Notification.objects.count(), copy.status, b.available_copies)
    import circulation.services as svc
    monkeypatch.setattr(svc, 'create_notification',
                        lambda *a, **k: (_ for _ in ()).throw(RuntimeError('loi nhan tao')))
    with pytest.raises(RuntimeError):
        CirculationService.borrow_book(users['r1'], copy)
    copy.refresh_from_db(); b.refresh_from_db()
    sau = (Loan.objects.count(), Notification.objects.count(), copy.status, b.available_copies)
    assert sau == truoc, 'Giao dịch lỗi để lại bản ghi mồ côi'


def test_tc127_khach_gui_post_muon(cli, catalog):
    copy = catalog['books'][0].copies.first()
    r = cli.post(f'/circulation/borrow/{copy.id}/')
    copy.refresh_from_db()
    assert r.status_code == 302 and '/login/' in r['Location']
    assert Loan.objects.count() == 0 and copy.status == 'Available'


def test_tc128_hieu_nang_my_books_va_fines(as_reader, users, catalog, loan_factory):
    for i in range(5):
        l = loan_factory(days_due=-2, book=catalog['books'][i])
        CirculationService.return_book(l)
    for i in range(5, 9):
        loan_factory(book=catalog['books'][i])
    do = {}
    for url in ('/circulation/my-books/', '/fines/'):
        t = []
        for _ in range(10):
            s = time.perf_counter(); r = as_reader.get(url); t.append((time.perf_counter() - s) * 1000)
            assert r.status_code == 200
        t.sort(); do[url] = round(t[5], 1)
    assert all(v < 1500 for v in do.values())
