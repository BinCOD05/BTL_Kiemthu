# INT1401 • Nhóm 05 | Kiểm thử hệ thống thư viện DT02

## L4 • v1.2 • 19/12/2026

109/109 bài tự động đạt. Đã kiểm tra lại 17 lỗi mở sau L3, gồm BUG-05 và BUG-09 đến BUG-24. Phạm vi gồm TC-38, TC-65 đến TC-128, 24 bài đơn vị và 20 kịch bản Selenium. Chưa chạy lại riêng từng ca trong 63 ca hộp đen còn lại.

[Hồ sơ và quyết định ở sheet 12–13](docs/INT1401_Nhom05_HoSoKiemThu.xlsx) · [Kết quả Django](reports/bao_cao_chay/L4_Django.xml) · [Kết quả Selenium](reports/bao_cao_chay/L4_Selenium.xml)

Chạy từ thư mục BTL_Kiemthu sau khi cài các gói ở bước 1.

```powershell
python sut/manage.py migrate
python -m pytest -c tests/regression/pytest.ini tests/regression tests/unit_whitebox -q
```

Đặt lịch hằng ngày cho `python sut/manage.py expire_reservations` và `python sut/manage.py send_due_reminders`. Lệnh thứ nhất chuyển chỗ đã hết hạn cho người kế tiếp. Lệnh thứ hai cập nhật trạng thái quá hạn.

**Chỉ chạy Selenium trên bản sao thử nghiệm.** Mỗi ca tự nạp lại dữ liệu và xóa các giao dịch trong cơ sở dữ liệu của bản sao.

## Kết quả trước sửa • L1–L3

46 yêu cầu • 128 ca hộp đen • 192 lượt thực thi • 24 lỗi

**Chưa phát hành v1.1. Trong 17 lỗi đang mở có 3 lỗi Critical và 4 lỗi High. Ưu tiên sửa BUG-13, BUG-14 và BUG-15 trước khi kiểm tra lại trên v1.2.**

L1 đạt 54/64 ca. L2 chạy lại cùng bộ và đạt 63/64. L3 kiểm tra 64 ca mới và đạt 47/64. Trong 17 ca trượt ở L3, TC-122 gặp lại BUG-05, 16 ca còn lại phát hiện lỗi mới.

| Thành viên | Yêu cầu phụ trách | Ca viết | Lỗi đối chiếu |
|---|---|---:|---:|
| Nguyễn Quang Bình (A48437) | YC-01, YC-02, YC-03, YC-04, YC-05, YC-11, YC-12, YC-13, YC-14, YC-15, YC-31, YC-32, YC-33, YC-40, YC-46 | 32 | 3 |
| Tạ Mai Anh (A49567) | YC-06, YC-07, YC-08, YC-09, YC-10, YC-28, YC-29, YC-30, YC-34, YC-35, YC-36, YC-39 | 32 | 1 |
| Nguyễn Nhất Duy (A48746) | YC-16, YC-17, YC-18, YC-19, YC-26, YC-27, YC-37, YC-38, YC-43, YC-44, YC-45 | 32 | 12 |
| Lê Xuân Ninh (A45988) | YC-20, YC-21, YC-22, YC-23, YC-24, YC-25, YC-41, YC-42 | 32 | 8 |

Phân công lỗi mới theo người viết ca phát hiện lỗi. BUG-08 giữ phân công cũ cho Bình. Xem [gói cá nhân](goi_gui_thanh_vien/) và [hướng dẫn Jira](jira_import/HUONG_DAN_IMPORT_JIRA_5_PHUT.md).

## Tài liệu và bằng chứng

- [Hồ sơ 12 sheet](docs/INT1401_Nhom05_HoSoKiemThu.xlsx) · [Kịch bản demo](docs/Demo_TaMaiAnh.md) · [Slide](Slide_BaoCao_BTL_Nhom05_DT02.pptx)
- [Đặc tả](docs/INT1401_Nhom05_DacTaYeuCau.docx) · [Kế hoạch](docs/INT1401_Nhom05_KeHoachKiemThu.docx) · [Tổng kết](docs/INT1401_Nhom05_BaoCaoTongKet.docx)
- [L3](reports/bao_cao_chay/bao_cao_chay_TC65_TC128.html) · [Độ phủ](reports/do_phu/index.html) · [Ảnh lỗi](evidence/anh/)
- 24 bài kiểm thử đơn vị. Độ phủ trên circulation/services.py đạt 93/94 câu lệnh và 29/30 nhánh. Bộ Selenium L2 đạt 20/20.
- [Nguồn hệ thống và giấy phép MIT](nguon_he_thong/THONG_TIN_NGUON_HE_THONG.md) · [Jira](https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38)

## Cài mới trong PowerShell từ BTL_Kiemthu

Chỉ nạp dữ liệu mẫu trên cơ sở dữ liệu mới. Demo hiện dùng cổng 8050. Bộ Selenium dùng cổng 8000.

### Bước 1: Cài đặt môi trường & khởi tạo dữ liệu mẫu
```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\pip install -r sut\requirements.txt pytest pytest-django pytest-cov pytest-html selenium

cd sut
..\.venv\Scripts\python manage.py migrate
..\.venv\Scripts\python seed_demo_data.py
..\.venv\Scripts\python manage.py runserver 127.0.0.1:8000
```

**Tài khoản thử nghiệm được nạp sẵn:**
- **Admin:** `admin` / `Admin@12345`
- **Thủ thư (`Librarian`):** `thuthu` / `ThuThu@12345`
- **Độc giả (`Reader`):** `docgia01`, `docgia02`, `docgia03` (cùng mật khẩu `DocGia@12345`)

### Bước 2: Chạy Kiểm thử Hộp trắng & Đo độ phủ nhánh (`pytest-cov`)
```powershell
cd tests\unit_whitebox
..\..\.venv\Scripts\pytest -v --cov=circulation.services --cov-branch --cov-report=term-missing --cov-report=html:..\..\reports\do_phu --html=..\..\reports\bao_cao_chay\unit_whitebox_report.html --self-contained-html
```

### Bước 3: Chạy Kiểm thử Tự động Giao diện Web (`Selenium WebDriver 4 + pytest POM`)
*(Yêu cầu máy chủ Django đang chạy ở `http://127.0.0.1:8000`)*
```powershell
Set-Location "C:\MyProject\Kiểm thử\BTL_Kiemthu"
.\.venv\Scripts\pytest tests\selenium_e2e -v --html=reports\bao_cao_chay\selenium_report_L2_regression.html --self-contained-html
```
