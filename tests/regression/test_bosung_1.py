# -*- coding: utf-8 -*-
"""Chạy ca kiểm thử bổ sung TC-65..TC-95.
Mỗi hàm kiểm chứng ĐÚNG kết quả mong đợi đã ghi ở Sheet 04."""
from datetime import date, timedelta
from decimal import Decimal
import pytest
from django.core import mail
from django.urls import reverse
from users.models import CustomUser, Notification
from books.models import Author, Book, BookCopy, BookReview, DigitalResource, Category, Publisher
from circulation.models import Loan, Fine, Reservation

pytestmark = pytest.mark.django_db


# ---------- Cụm 02: danh mục, tìm kiếm, đánh giá ----------
def test_tc65_tim_theo_ten_tac_gia(as_reader, catalog):
    r = as_reader.get('/books/', {'q': 'Nguyen Nhat Anh'})
    tong = r.context['page_obj'].paginator.count
    dung_tac_gia = all(b.author and b.author.author_name == 'Nguyen Nhat Anh' for b in r.context['books'])
    assert r.status_code == 200 and tong == 9 and dung_tac_gia


def test_tc66_tu_khoa_rong(as_reader, catalog):
    a = as_reader.get('/books/', {'q': ''}); b = as_reader.get('/books/')
    na, nb = len(a.context['books']), len(b.context['books'])
    assert a.status_code == 200 and na == nb == 8
    assert a.context['page_obj'].paginator.count == b.context['page_obj'].paginator.count == 9


def test_tc67_ky_tu_dac_biet(as_reader, catalog):
    codes = []
    for q in ["' OR 1=1 --", '<script>alert(1)</script>']:
        r = as_reader.get('/books/', {'q': q})
        codes.append(r.status_code)
        assert b'<script>alert(1)</script>' not in r.content
    assert codes == [200, 200]


def test_tc68_bien_phan_trang(as_reader, catalog):
    r2 = as_reader.get('/books/', {'page': 2})
    r999 = as_reader.get('/books/', {'page': 999})
    assert r2.status_code == 200 and len(r2.context['books']) == 1
    assert r999.status_code == 200


def test_tc69_trang_khong_phai_so(as_reader, catalog):
    r = as_reader.get('/books/', {'page': 'abc'})
    assert r.status_code == 200


def test_tc70_the_loai_khong_ton_tai(as_reader, catalog):
    r = as_reader.get('/books/', {'category': 99999})
    assert r.status_code == 200 and len(r.context['books']) == 0


def test_tc71_chi_tiet_sach_khong_ton_tai(as_reader):
    r = as_reader.get('/books/99999/')
    assert r.status_code == 404


def test_tc72_mot_danh_gia_moi_doc_gia(as_reader, catalog, users):
    b = catalog['books'][0]
    as_reader.post(f'/books/{b.id}/review/', {'rating': 5, 'comment': 'tot'})
    as_reader.post(f'/books/{b.id}/review/', {'rating': 2, 'comment': 'xem lai'})
    qs = BookReview.objects.filter(book=b, user=users['r1'])
    b.refresh_from_db()
    assert qs.count() == 1 and qs.first().rating == 2


def test_tc73_xoa_danh_gia_nguoi_khac(as_reader, as_reader2, catalog, users):
    b = catalog['books'][0]
    as_reader2.post(f'/books/{b.id}/review/', {'rating': 4, 'comment': 'cua r2'})
    rv = BookReview.objects.get(user=users['r2'])
    r = as_reader.post(f'/books/review/{rv.id}/delete/')
    assert r.status_code == 404 and BookReview.objects.filter(id=rv.id).exists()


def test_tc74_khach_gui_danh_gia(cli, catalog):
    b = catalog['books'][0]
    r = cli.post(f'/books/{b.id}/review/', {'rating': 5, 'comment': 'test'})
    assert r.status_code == 302 and '/login/' in r['Location'] and BookReview.objects.count() == 0


def test_tc75_danh_sach_thong_bao(as_reader, users):
    for i in range(3):
        Notification.objects.create(user=users['r1'], title=f'tb{i}', message='x', is_read=(i == 0))
    r = as_reader.get('/notifications/')
    d = r.json()
    assert r.status_code == 200 and len(d['notifications']) == 3 and d['unread_count'] == 2


def test_tc76_danh_dau_mot_thong_bao(as_reader, users):
    a = Notification.objects.create(user=users['r1'], title='a', message='x')
    Notification.objects.create(user=users['r1'], title='b', message='x')
    as_reader.post(f'/notifications/{a.id}/read/')
    a.refresh_from_db()
    con_lai = Notification.objects.filter(user=users['r1'], is_read=False).count()
    assert a.is_read is True and con_lai == 1


def test_tc77_danh_dau_tat_ca(as_reader, as_reader2, users):
    Notification.objects.create(user=users['r1'], title='a', message='x')
    Notification.objects.create(user=users['r2'], title='b', message='x')
    as_reader.post('/notifications/read-all/')
    n1 = Notification.objects.filter(user=users['r1'], is_read=False).count()
    n2 = Notification.objects.filter(user=users['r2'], is_read=False).count()
    assert n1 == 0 and n2 == 1


def test_tc78_danh_dau_thong_bao_nguoi_khac(as_reader, users):
    k = Notification.objects.create(user=users['r2'], title='cua r2', message='x')
    r = as_reader.post(f'/notifications/{k.id}/read/')
    k.refresh_from_db()
    assert r.status_code == 404 and k.is_read is False


def test_tc79_tai_len_roi_xoa_tai_nguyen_so(as_lib, catalog, settings, tmp_path):
    settings.MEDIA_ROOT = str(tmp_path)
    b = catalog['books'][0]
    from django.core.files.uploadedfile import SimpleUploadedFile
    f = SimpleUploadedFile('mau.pdf', b'%PDF-1.4 noi dung thu', content_type='application/pdf')
    as_lib.post(f'/books/{b.id}/digital/upload/', {'file_type': 'PDF', 'file': f})
    res = DigitalResource.objects.filter(book=b).first()
    sau_tai = (res is not None, getattr(res, 'access_level', None))
    as_lib.post(f'/books/digital/{res.id}/delete/')
    assert sau_tai == (True, 'Member')
    assert DigitalResource.objects.filter(book=b).count() == 0 and Book.objects.filter(id=b.id).exists()


def test_tc80_doc_gia_mo_trang_tai_len(as_reader, catalog):
    r = as_reader.get(f'/books/{catalog["books"][0].id}/digital/upload/')
    assert r.status_code == 403


def test_tc81_tai_xuong_tang_bo_dem(as_reader, catalog, settings, tmp_path):
    settings.MEDIA_ROOT = str(tmp_path)
    from django.core.files.base import ContentFile
    res = DigitalResource.objects.create(book=catalog['books'][0], file_type='PDF')
    res.file.save('tai_lieu.pdf', ContentFile(b'%PDF-1.4 noi dung'), save=True)
    truoc = res.download_count
    r = as_reader.get(f'/books/digital/{res.id}/download/')
    res.refresh_from_db()
    assert r.status_code == 200 and res.download_count == truoc + 1


def test_tc82_tai_xuong_khong_co_tep(as_reader, catalog):
    res = DigitalResource.objects.create(book=catalog['books'][0], file_type='PDF')
    r = as_reader.get(f'/books/digital/{res.id}/download/')
    res.refresh_from_db()
    assert r.status_code == 404 and res.download_count == 0


# ---------- Cụm 01: tài khoản, khôi phục mật khẩu, phân quyền ----------
def test_tc83_yeu_cau_khoi_phuc_mat_khau(cli, users):
    r = cli.post('/password-reset/', {'email': users['r1'].email})
    assert r.status_code == 302 and 'password-reset/done' in r['Location'] and len(mail.outbox) == 1


def test_tc84_khoi_phuc_email_khong_ton_tai(cli, users):
    r = cli.post('/password-reset/', {'email': 'khongtontai@example.com'})
    assert r.status_code == 302 and 'password-reset/done' in r['Location'] and len(mail.outbox) == 0


def _link_dat_lai(cli, user):
    cli.post('/password-reset/', {'email': user.email})
    import re as _re
    return _re.search(r'/password-reset-confirm/[^\s]+', mail.outbox[-1].body).group(0)


def test_tc85_dat_lai_mat_khau_bang_token(cli, users):
    link = _link_dat_lai(cli, users['r1'])
    r1 = cli.get(link, follow=True)
    url_dat = r1.redirect_chain[-1][0] if r1.redirect_chain else link
    cli.post(url_dat, {'new_password1': 'MatKhauMoi@2026', 'new_password2': 'MatKhauMoi@2026'})
    c2 = cli.__class__()
    moi = c2.login(username=users['r1'].username, password='MatKhauMoi@2026')
    cu = c2.login(username=users['r1'].username, password='Password@123')
    assert moi is True and cu is False


def test_tc86_token_dung_lai_lan_hai(cli, users):
    link = _link_dat_lai(cli, users['r1'])
    r1 = cli.get(link, follow=True)
    url_dat = r1.redirect_chain[-1][0] if r1.redirect_chain else link
    cli.post(url_dat, {'new_password1': 'MatKhauMoi@2026', 'new_password2': 'MatKhauMoi@2026'})

    lai = cli.get(link, follow=True)
    noi_dung = lai.content.decode('utf-8', 'replace').lower()
    cli.post(link, {'new_password1': 'KeTanCong@2026', 'new_password2': 'KeTanCong@2026'})
    c2 = cli.__class__()
    doi_duoc = c2.login(username=users['r1'].username, password='KeTanCong@2026')
    co_canh_bao = any(t in noi_dung for t in ('invalid', 'expired', 'không hợp lệ', 'hết hạn'))
    assert doi_duoc is False, 'Token đã dùng vẫn đổi được mật khẩu'
    assert co_canh_bao, 'Trang không báo liên kết đã hết hiệu lực'


def test_tc87_mat_khau_thuan_so(cli, roles):
    r = cli.post('/register/', {'username': 'nguoimoi', 'first_name': 'Nguoi', 'last_name': 'Moi',
                                'email': 'nguoimoi@example.com', 'phone': '0900000000',
                                'password1': '12345678', 'password2': '12345678'})
    tao = CustomUser.objects.filter(username='nguoimoi').exists()
    loi = r.context['form'].errors.as_text() if r.status_code == 200 and r.context.get('form') else ''
    assert not tao and 'numeric' in loi.lower()


def test_tc88_endpoint_tu_choi_get(as_reader, loan_factory, catalog, users):
    loan = loan_factory()
    rs = Reservation.objects.create(user=users['r1'], book=catalog['books'][5], status='Pending',
                                    expiry_date=date.today() + timedelta(days=7))
    tb = Notification.objects.create(user=users['r1'], title='Thu nghiem', message='x')
    copy = catalog['books'][1].copies.first()
    han_cu = loan.due_date
    ma = {}
    for ten, url in [('borrow', f'/circulation/borrow/{copy.id}/'),
                     ('return', f'/circulation/return/{loan.id}/'),
                     ('renew', f'/circulation/renew/{loan.id}/'),
                     ('reserve', f'/circulation/reserve/{catalog["books"][5].id}/'),
                     ('cancel', f'/circulation/reservation/{rs.id}/cancel/'),
                     ('đánh dấu 1 thông báo', f'/notifications/{tb.id}/read/'),
                     ('đánh dấu tất cả thông báo', '/notifications/read-all/')]:
        ma[ten] = as_reader.get(url).status_code
    loan.refresh_from_db(); copy.refresh_from_db(); tb.refresh_from_db()
    nhan = sorted({k for k, v in ma.items() if v != 405})
    assert not nhan, f'Các endpoint sau vẫn đổi được dữ liệu bằng GET: {nhan}'
    assert loan.due_date == han_cu and copy.status == 'Available' and not tb.is_read


ADMIN_URLS = ['/books/manage/', '/books/add/', '/books/authors/', '/books/categories/',
              '/books/publishers/', '/readers/', '/readers/create/', '/reports/']


def test_tc89_trang_quan_tri_django(users, catalog):
    from django.test import Client
    ket = {}
    for ten in ('r1', 'lib', 'staff'):
        c = Client(raise_request_exception=False); c.force_login(users[ten])
        r = c.get('/admin/')
        ket[ten] = (r.status_code, r.get('Location', ''))

    mo_duoc = {}
    for ten in ('lib', 'admin'):
        c = Client(raise_request_exception=False); c.force_login(users[ten])
        mo_duoc[ten] = {u for u in ADMIN_URLS if c.get(u).status_code == 200}
    giong_nhau = mo_duoc['lib'] == mo_duoc['admin']

    assert ket['r1'][0] == 302 and 'admin/login' in ket['r1'][1]
    assert ket['lib'][0] == 302 and 'admin/login' in ket['lib'][1]
    assert ket['staff'][0] == 200
    assert giong_nhau, 'Hai vai Admin và Librarian không có cùng tập quyền như ghi nhận ở NV-10'


# ---------- Cụm 04: trả sách và tiền phạt ----------
def test_tc90_phat_30_ngay(users, loan_factory):
    from circulation.services import CirculationService
    loan = loan_factory(days_due=-30)
    CirculationService.return_book(loan)
    loan.refresh_from_db(); users['r1'].refresh_from_db()
    f = Fine.objects.get(loan=loan)
    assert loan.fine_amount == Decimal('150.00') and f.status == 'Unpaid'
    assert users['r1'].total_fines == Decimal('150.00')


def test_tc91_thanh_toan_mot_phan(as_reader, users, loan_factory):
    loan = loan_factory(days_due=-4)
    from circulation.services import CirculationService
    CirculationService.return_book(loan)
    f = Fine.objects.get(loan=loan)
    as_reader.post(f'/circulation/pay-fine/{f.id}/', {'amount': '10.00'})
    f.refresh_from_db()
    assert f.status == 'Partially Paid' and f.paid_amount == Decimal('10.00')
    for invalid in ('0', '-1', '11', '1.001', 'NaN'):
        response = as_reader.post(f'/circulation/pay-fine/{f.id}/', {'amount': invalid})
        assert response.status_code == 200 and response.context['error']
    users['r1'].refresh_from_db()
    assert users['r1'].total_fines == Decimal('10.00')
    as_reader.post(f'/circulation/pay-fine/{f.id}/')
    f.refresh_from_db()
    assert f.status == 'Paid' and f.paid_amount == f.amount


def test_tc92_thanh_toan_lai_khoan_da_paid(as_reader, users, loan_factory, catalog):
    from circulation.services import CirculationService
    l1 = loan_factory(days_due=-4, book=catalog['books'][0])
    CirculationService.return_book(l1)
    f = Fine.objects.get(loan=l1)
    as_reader.post(f'/circulation/pay-fine/{f.id}/')
    l2 = loan_factory(days_due=-2, book=catalog['books'][1])
    CirculationService.return_book(l2)
    users['r1'].refresh_from_db()
    truoc = users['r1'].total_fines
    as_reader.post(f'/circulation/pay-fine/{f.id}/')
    f.refresh_from_db(); users['r1'].refresh_from_db()
    assert f.status == 'Paid' and users['r1'].total_fines == truoc


def test_tc93_total_fines_khong_am(as_reader, users, loan_factory):
    from circulation.services import CirculationService
    loan = loan_factory(days_due=-4)
    CirculationService.return_book(loan)
    f = Fine.objects.get(loan=loan)
    u = users['r1']; u.total_fines = Decimal('5.00'); u.save()
    as_reader.post(f'/circulation/pay-fine/{f.id}/')
    u.refresh_from_db()
    assert u.total_fines == Decimal('0.00')


def test_tc94_tinh_lai_available_copies(users, catalog):
    from circulation.services import CirculationService
    b = catalog['books'][0]
    BookCopy.objects.create(book=b, barcode=f'{b.id}-002', status='Available')
    BookCopy.objects.create(book=b, barcode=f'{b.id}-003', status='Damaged')
    copy = b.copies.filter(status='Available').first()
    loan = Loan.objects.create(user=users['r1'], copy=copy, status='Active',
                               due_date=date.today() + timedelta(days=7))
    copy.status = 'Issued'; copy.save()
    CirculationService.return_book(loan)
    b.refresh_from_db()
    assert b.available_copies == 2


def test_tc95_tra_sach_phieu_nguoi_khac(as_reader, users, loan_factory):
    loan = loan_factory(user=users['r2'])
    r = as_reader.post(f'/circulation/return/{loan.id}/')
    loan.refresh_from_db(); loan.copy.refresh_from_db()
    assert r.status_code == 404 and loan.status == 'Active' and loan.copy.status == 'Issued'
