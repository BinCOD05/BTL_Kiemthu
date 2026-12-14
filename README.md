# Bài Tập Lớn Kiểm Thử và Đảm Bảo Chất Lượng Phần Mềm (INT1401) – Nhóm N05

**Đề tài `DT02`:** Kiểm thử toàn diện **Hệ thống Quản lý Thư viện trực tuyến (Online Library Management System)**  
**Lớp:** `[Class_4] Kiểm thử K1_2627` – Trường Đại học Thăng Long  
**Giảng viên hướng dẫn:** Cô **Đinh Thị Thuý** (`thuydt@thanglong.edu.vn`)

---

## 1. Thành viên Nhóm N05 & Phân công

| STT | Mã SV | Họ và tên | Vai trò | Cụm chức năng & Hạng mục phụ trách |
|:---:|:---:|---|---|---|
| 1 | **A48437** | **Nguyễn Quang Bình** | Nhóm trưởng | Xác thực, Phân quyền RBAC (`YC-01..05`), Mượn sách & Hạn mức (`YC-11..15`), Bảo mật (`YC-31..32`), Khung **Selenium POM** |
| 2 | **A48746** | **Nguyễn Nhất Duy** | Thành viên | Trả sách & Tính phạt quá hạn (`YC-16..19`), Quản trị sách & Độc giả (`YC-26..27`), **Unit Test Hộp trắng** (`pytest-cov`) |
| 3 | **A45988** | **Lê Xuân Ninh** | Thành viên | Gia hạn & Đặt trước (`YC-20..25`), Phân tích **Lớp tương đương – Giá trị biên – Bảng quyết định** |
| 4 | **A49567** | **Tạ Mai Anh** | Thành viên | Danh mục & Tìm kiếm (`YC-06..10`), Thống kê Dashboard (`YC-28`), Kiểm thử Phi chức năng (`YC-29..30`), Tổng hợp **Jira Dashboard & Slide** |

---

## 2. Hệ thống dưới kiểm thử (System Under Test – SUT)

- **Tên hệ thống:** Online Library Management System
- **Nguồn gốc mã nguồn mở:** https://github.com/sarathy7-tech/online-library-management-system
- **Giấy phép hợp lệ:** **MIT License** (xem [nguon_he_thong/LICENSE_MIT.txt](nguon_he_thong/LICENSE_MIT.txt) & [THONG_TIN_NGUON_HE_THONG.md](nguon_he_thong/THONG_TIN_NGUON_HE_THONG.md))
- **Hai phiên bản đối chứng kiểm thử (lưu bằng Git Tag trong repo):**
  - `v1.0-baseline` (Commit gốc `442911b`): Dùng cho **Lượt chạy 1 (`L1`)** để phát hiện và chụp bằng chứng lỗi thật.
  - `v1.1-fixed`: Phiên bản khắc phục **7/8 lỗi** để chạy **Lượt chạy 2 (`L2` – Kiểm thử xác nhận & Hồi quy)**.
- **Công nghệ:** Python 3.13 · Django 6.0.8 · SQLite 3 · Bootstrap 5 (3 vai trò: `Admin`, `Librarian` – Thủ thư, `Reader` – Độc giả).
- **Liên kết Không gian Quản lý Kiểm thử Jira Cloud (Nhóm N05 – `DT02`):**
  - **Jira Dashboard:** https://zshuriken579-1795577654547.atlassian.net/jira/dashboards/10034
  - **Jira Board (`DT02`):** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
  - **Bộ lọc 40 Issues (`32 Stories + 8 Bugs`):** https://zshuriken579-1795577654547.atlassian.net/issues?filter=10039

---

## 3. Tóm tắt Kết quả Kiểm thử Đạt được

| Hạng mục kiểm thử | Số lượng / Kết quả Lượt 1 (`v1.0`) | Kết quả Lượt 2 (`v1.1` Hồi quy) | Nơi lưu bằng chứng trong Repo |
|---|---|---|---|
| **Đặc tả yêu cầu (SRS / Jira Stories)** | **32 Yêu cầu** (`28` Chức năng/Nghiệp vụ + `4` Phi chức năng) | Độ phủ truy vết **100% (32/32)** | `jira_import/01_Jira_Stories_Import.csv`, `docs/` |
| **Kiểm thử Hộp đen (Jira AIO Tests)** | **64 Test Cases** → `55 Pass / 9 Fail` (`85.9%`) | **`63 Pass / 1 Open`** (**`98.4%`**) | `jira_import/02_DT02_AIO_Tests_Linked_DT02.csv` |
| **Quản lý Lỗi (Jira Bug Tracking)** | Phát hiện **8 Bugs thực tế** (`2 Critical, 3 High, 3 Medium`) | **Đã sửa & đóng `7/8 Bugs`** (`0` Critical/High mở; `BUG-05` Medium dời `v1.2`) | `evidence/anh/BUG-01..08.png`, `jira_import/03_Jira_Bugs_Import.csv` |
| **Kiểm thử Hộp trắng (Unit Test & CFG)** | **24 Unit Tests** (`WB-01..24`) → `20 Pass / 4 Fail` | **`24/24 Pass (100%)`** · Độ phủ câu lệnh & nhánh **`98%`** | `tests/unit_whitebox/`, `reports/do_phu/index.html` |
| **Kiểm thử Tự động Web (Selenium POM)** | **20 Kịch bản E2E POM** (+ `2` luồng Selenium IDE `.side`) | **`20/20 Pass (100%)`** chạy ổn định | `tests/selenium_e2e/`, `reports/bao_cao_chay/` |

---

## 4. Cấu trúc Thư mục Dự án

```text
BTL_Nhom05_DT02/
├── sut/                                         # Mã nguồn hệ thống Quản lý thư viện (Django + SQLite)
│   ├── books/ · circulation/ · users/           # Các module nghiệp vụ (CirculationService ở circulation/services.py)
│   └── seed_demo_data.py                        # Script tạo 5 tài khoản mẫu & 10 đầu sách (19 bản sao)
├── tests/
│   ├── unit_whitebox/                           # 24 bài Unit Test Hộp trắng theo đường đi cơ bản V(G)
│   └── selenium_e2e/                            # 20 bài kiểm thử tự động E2E theo Page Object Model + tệp .side
├── reports/
│   ├── do_phu/index.html                        # Báo cáo HTML đo độ phủ nhánh pytest-cov (98% coverage)
│   └── bao_cao_chay/                            # Báo cáo pytest-html của Unit Test, Selenium L1 & Selenium L2
├── evidence/anh/                                # 8 ảnh chụp màn hình bằng chứng lỗi thật (BUG-01..BUG-08.png)
├── jira_import/                                 # Bộ CSV import trực tiếp lên Jira Cloud & AIO Tests + Hướng dẫn
├── docs/                                        # Hồ sơ Excel 10 sheet, Kế hoạch kiểm thử & Báo cáo tổng kết (.docx)
├── nguon_he_thong/                              # Giấy phép MIT License & thông tin commit hệ thống gốc
└── Slide_BaoCao_BTL_Nhom05_DT02.pptx            # Slide thuyết trình bảo vệ Bài tập lớn
```

---

## 5. Hướng dẫn Cài đặt & Chạy lại Toàn bộ Bộ Kiểm thử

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
cd C:\Users\admin\Desktop\BTL_Nhom05_DT02
.\.venv\Scripts\pytest tests\selenium_e2e -v --html=reports\bao_cao_chay\selenium_report_L2_regression.html --self-contained-html
```
