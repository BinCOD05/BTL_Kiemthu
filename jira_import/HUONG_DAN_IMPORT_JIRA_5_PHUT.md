# Hướng Dẫn Đẩy Toàn Bộ BTL Nhóm N05 (DT02) Lên Jira & AIO Tests Trong 5 Phút

Site Jira của nhóm: **`https://zshuriken579-1795577654547.atlassian.net`**

---

## Bước 1: Tạo Project (Space) mới riêng cho Bài Tập Lớn (1 phút)
1. Mở `https://zshuriken579-1795577654547.atlassian.net` -> bấm **Projects** -> **Create project** -> chọn **Scrum** (hoặc **Kanban**) -> **Team-managed** (hoặc Company-managed).
2. Điền thông tin:
   - **Name:** `BTL Kiểm Thử Nhóm N05 - Quản Lý Thư Viện (DT02)`
   - **Key:** Đặt là **`DT02`** *(nếu đặt Key khác, ví dụ `LIB`, chỉ cần chạy lệnh `python jira_import/relink_project_key.py LIB` là có ngay file CSV khớp mã `LIB-1..LIB-32`!)*.
3. Vào **Project settings -> Access -> Add people**, mời đủ:
   - 4 thành viên Nhóm N05 (`Nguyễn Quang Bình`, `Nguyễn Nhất Duy`, `Lê Xuân Ninh`, `Tạ Mai Anh`)
   - Giảng viên: **`thuydt@thanglong.edu.vn`** (quyền Administrator / Member để cô xem được cả Jira lẫn AIO Tests & Dashboard).

---

## Bước 2: Import 1 phát 32 Yêu cầu (Stories: `DT02-1` → `DT02-32`) (1 phút)
1. Trên thanh trên cùng Jira, bấm biểu tượng **⚙️ (Settings) -> System -> External System Import -> CSV** *(hoặc vào **Filters -> View all issues -> `...` -> Import issues from CSV**)*.
2. Chọn file: **`jira_import/01_Jira_Stories_Import.csv`**.
3. Chọn **Import to Project**: `BTL Kiểm Thử Nhóm N05 (DT02)`.
4. Map các cột:
   - `Issue Type` -> **Issue Type**
   - `Summary` -> **Summary**
   - `Description` -> **Description**
   - `Priority` -> **Priority**
   - `Labels` -> **Labels**
5. Bấm **Begin Import** -> hệ thống tạo ngay **32 Stories (`DT02-1` đến `DT02-32`)**!

---

## Bước 3: Import 1 phát 64 Test Case vào AIO Tests (1 phút)
1. Mở Project `DT02` -> bấm menu **AIO Tests** bên thanh trái.
2. Vào **Cases -> Import Cases -> Import from CSV**.
3. Chọn file: **`jira_import/02_DT02_AIO_Tests_Linked_DT02.csv`** *(nếu Story đầu tiên của bạn bắt đầu từ số khác 1, chạy `python jira_import/relink_project_key.py DT02 <số_bắt_đầu>` trước khi upload)*.
4. Map đúng 10 cột chuẩn (giống hệt bài OrangeHRM):
   - `Title` -> Title
   - `Description` -> Description
   - `Pre-condition` -> Pre-condition
   - `Folder` -> Folder (tự động chia thành 6 thư mục chức năng!)
   - `Priority` -> Priority
   - `Type` -> Type
   - `Requirements` -> **Requirements (Jira Issue Key)** (tự động link 100% với 32 Stories!)
   - `Step` -> Step
   - `Data` -> Data
   - `Expected Result` -> Expected Result
5. Nhấn **Import** -> có ngay **64 Test Cases** được chia gọn vào 6 Folder và link sẵn với 32 Stories!

---

## Bước 4: Import 8 Bug thật + Đính kèm 8 ảnh bằng chứng & Chạy 2 Test Cycles (2 phút)
1. Quay ra **Import issues from CSV** của Jira -> chọn file **`jira_import/03_Jira_Bugs_Import.csv`** -> import vào Project `DT02` -> tạo ngay **8 Bugs (`BUG-01` → `BUG-08`)** (`DT02-33` → `DT02-40`).
2. Mở từng Bug từ `BUG-01` đến `BUG-08`, kéo thả tệp ảnh tương ứng từ thư mục **`evidence/anh/`** vào phần đính kèm:
   - `BUG-01` ⬅ `BUG-01_Renew_Allowed_When_Reserved_By_Another_Reader.png` *(Sau L2 chuyển trạng thái -> **Done**)*
   - `BUG-02` ⬅ `BUG-02_Renew_Exceeds_Max_Renews_Limit.png` *(Sau L2 -> **Done**)*
   - `BUG-03` ⬅ `BUG-03_Overdue_Loan_Renewed_Without_Fine.png` *(Sau L2 -> **Done**)*
   - `BUG-04` ⬅ `BUG-04_Borrower_Reserves_Own_Active_Book.png` *(Sau L2 -> **Done**)*
   - `BUG-05` ⬅ `BUG-05_Returned_Book_Not_Held_For_Reservation.png` *(Để trạng thái **To Do / Open** — lỗi Medium có kế hoạch cho bản v1.2)*
   - `BUG-06` ⬅ `BUG-06_Staff_Dashboard_Overdue_Count_Zero.png` *(Sau L2 -> **Done**)*
   - `BUG-07` ⬅ `BUG-07_Edit_Reader_Negative_Borrowing_Limit.png` *(Sau L2 -> **Done**)*
   - `BUG-08` ⬅ `BUG-08_Books_Pagination_Raw_Template_Tag.png` *(Sau L2 -> **Done**)*
3. Trong **AIO Tests -> Cycles**, tạo **2 Test Cycles**:
   - **`Cycle 1 - L1 Baseline (v1.0)`**: Add toàn bộ 64 Test Cases -> đánh **Failed** cho 9 ca (`TC-12, TC-21, TC-38, TC-45, TC-46, TC-47, TC-52, TC-57, TC-58`, gắn Defect tương ứng `BUG-01..BUG-08`), còn lại **55 ca Passed**!
   - **`Cycle 2 - L2 Regression (v1.1)`**: Add toàn bộ 64 Test Cases -> **63 ca Passed**, chỉ còn duy nhất `TC-38` (`BUG-05`) để Failed/Deferred!

---

## Bước 5: Tạo Jira Dashboard để lấy Link nộp bài
1. Trên thanh menu Jira -> **Dashboards -> Create dashboard**:
   - Tên: `Dashboard BTL Kiểm Thử Nhóm N05 - DT02 (Quản Lý Thư Viện)`
   - **Viewers / Access**: Chọn Project `DT02` (hoặc Organization) để cô Thuý mở link thấy ngay.
2. Thêm 3–4 Gadgets đẹp mắt:
   - **Pie Chart**: Project `DT02`, Statistic Type = `Status` (hoặc Filter `issuetype = Bug` theo `Priority` / `Status`: 7 Done, 1 Open).
   - **Two Dimensional Filter Statistics**: `Issue Type` × `Status` (32 Stories, 8 Bugs).
   - **Filter Results**: Danh sách 8 Bugs phát hiện trên hệ thống thư viện.
3. Copy **Link Dashboard Jira + Link Project Jira** để nộp lên MS Teams!
