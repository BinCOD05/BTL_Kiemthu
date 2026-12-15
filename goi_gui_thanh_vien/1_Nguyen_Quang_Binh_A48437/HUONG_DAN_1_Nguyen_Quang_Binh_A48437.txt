# HƯỚNG DẪN TỰ LÀM PHẦN VIỆC TRÊN JIRA & AIO TESTS (5–7 PHÚT)
**Thành viên:** Nguyễn Quang Bình (A48437) — Nhóm trưởng Nhóm N05
**Cụm phụ trách:** 01. Xác thực & Phân quyền (YC-01..05) + 03. Mượn sách & Hạn mức (YC-11..15) + Bảo mật & Tự động hóa (YC-31..32)
**Khối lượng của riêng bạn:** 12 Stories (YC-01..YC-05, YC-11..YC-15, YC-31..YC-32) | 25 Test Cases (TC-01..TC-10, TC-21..TC-32, TC-62..TC-64) | 1 Bug(s) (BUG-08)

> **QUAN TRỌNG:** Đăng nhập đúng **tài khoản Jira cá nhân của bạn** để toàn bộ Story, Test Case (`Created By`), Bug (`Reporter`) và kết quả chạy Cycle (`Executed By`) đều lưu dấu vết mang tên bạn!

## LINK TRUY CẬP NHANH
- **Jira Board Project DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
- **AIO Tests của DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06

*(Ghi chú Nhóm trưởng: Bạn là Nhóm trưởng: sau khi xóa sạch dữ liệu cũ trên DT02, bạn tạo sẵn 2 khung Cycle trống (`Cycle 1 - L1 Baseline (v1.0)` và `Cycle 2 - L2 Regression (v1.1)`) trong AIO Tests để cả 4 người cùng vào thêm ca và bấm chạy phần của mình.)*

---
## BƯỚC 1: Tự tạo 12 Stories (YC-01..YC-05, YC-11..YC-15, YC-31..YC-32) trên Jira Project DT02
- **Cách nhanh (nếu có nút Import CSV):** Vào `All work / Filters -> ... -> Import issues from CSV` chọn file **`1_Stories_1_Nguyen_Quang_Binh_A48437_12YC.csv`**.
- **Cách chắc ăn 100% (ai cũng làm được):** Bấm nút xanh **`+ Create`** trên cùng ➔ chọn Space: **`DT02`**, Work type: **`Story`**, Assignee: **chính bạn** ➔ copy-paste lần lượt từng Story dưới đây (mất ~2 phút):

### Story 1: `YC-01` (Priority: `High`)
- **Summary:** `[YC-01] Đăng ký tài khoản Độc giả mới với username và email duy nhất, mặc định gán vai Reader và hạn mức mượn 5 cuốn.`
- **Description:**
```text
Mã yêu cầu: YC-01
Cụm chức năng: 01. Xác thực & Phân quyền
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Đăng ký tài khoản Độc giả mới với username và email duy nhất, mặc định gán vai Reader và hạn mức mượn 5 cuốn.
Luật nghiệp vụ / Ngưỡng đo: Username không trùng; mật khẩu >= 8 ký tự không thuần số.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 2: `YC-02` (Priority: `High`)
- **Summary:** `[YC-02] Đăng nhập hệ thống và điều hướng đúng theo vai trò: Reader vào /dashboard/, Librarian và Admin vào /staff-dash`
- **Description:**
```text
Mã yêu cầu: YC-02
Cụm chức năng: 01. Xác thực & Phân quyền
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Đăng nhập hệ thống và điều hướng đúng theo vai trò: Reader vào /dashboard/, Librarian và Admin vào /staff-dashboard/.
Luật nghiệp vụ / Ngưỡng đo: Sai thông tin đăng nhập báo lỗi 'Invalid username or password.'
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 3: `YC-03` (Priority: `Medium`)
- **Summary:** `[YC-03] Đăng xuất tài khoản xóa phiên làm việc hiện tại và chuyển hướng về trang /login/.`
- **Description:**
```text
Mã yêu cầu: YC-03
Cụm chức năng: 01. Xác thực & Phân quyền
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Đăng xuất tài khoản xóa phiên làm việc hiện tại và chuyển hướng về trang /login/.
Luật nghiệp vụ / Ngưỡng đo: Sau khi logout không truy cập lại được trang yêu cầu đăng nhập.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 4: `YC-04` (Priority: `High`)
- **Summary:** `[YC-04] Phân quyền truy cập theo vai trò (RBAC): Độc giả (Reader) bị chặn truy cập các trang quản trị sách, độc giả và`
- **Description:**
```text
Mã yêu cầu: YC-04
Cụm chức năng: 01. Xác thực & Phân quyền
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Phân quyền truy cập theo vai trò (RBAC): Độc giả (Reader) bị chặn truy cập các trang quản trị sách, độc giả và báo cáo của Thủ thư.
Luật nghiệp vụ / Ngưỡng đo: Decorator @role_required('Admin', 'Librarian') kiểm soát quyền.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 5: `YC-05` (Priority: `Low`)
- **Summary:** `[YC-05] Độc giả xem hồ sơ cá nhân, cập nhật thông tin liên hệ và tải thẻ thư viện định dạng PDF.`
- **Description:**
```text
Mã yêu cầu: YC-05
Cụm chức năng: 01. Xác thực & Phân quyền
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Độc giả xem hồ sơ cá nhân, cập nhật thông tin liên hệ và tải thẻ thư viện định dạng PDF.
Luật nghiệp vụ / Ngưỡng đo: File thẻ thư viện xuất đúng định dạng PDF A4.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 6: `YC-11` (Priority: `High`)
- **Summary:** `[YC-11] Độc giả mượn bản sao sách đang ở trạng thái Available, hệ thống tạo phiếu Loan Active với hạn trả 14 ngày.`
- **Description:**
```text
Mã yêu cầu: YC-11
Cụm chức năng: 03. Mượn sách & Hạn mức
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Độc giả mượn bản sao sách đang ở trạng thái Available, hệ thống tạo phiếu Loan Active với hạn trả 14 ngày.
Luật nghiệp vụ / Ngưỡng đo: Bản sao chuyển sang Issued; available_copies của đầu sách giảm đi 1.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 7: `YC-12` (Priority: `High`)
- **Summary:** `[YC-12] Từ chối cho mượn đối với bản sao không ở trạng thái Available (Issued, Reserved, Lost, Damaged).`
- **Description:**
```text
Mã yêu cầu: YC-12
Cụm chức năng: 03. Mượn sách & Hạn mức
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Từ chối cho mượn đối với bản sao không ở trạng thái Available (Issued, Reserved, Lost, Damaged).
Luật nghiệp vụ / Ngưỡng đo: Ném ngoại lệ ValidationError và giữ nguyên tồn kho.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 8: `YC-13` (Priority: `High`)
- **Summary:** `[YC-13] Kiểm soát hạn mức mượn tối đa theo từng độc giả (borrowing_limit): chặn mượn mới khi tổng số phiếu Active + Ov`
- **Description:**
```text
Mã yêu cầu: YC-13
Cụm chức năng: 03. Mượn sách & Hạn mức
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Kiểm soát hạn mức mượn tối đa theo từng độc giả (borrowing_limit): chặn mượn mới khi tổng số phiếu Active + Overdue đạt hạn mức.
Luật nghiệp vụ / Ngưỡng đo: Cho phép mượn khi active_loans < borrowing_limit; từ chối khi active_loans >= borrowing_limit.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 9: `YC-14` (Priority: `High`)
- **Summary:** `[YC-14] Chặn mượn sách mới khi độc giả đang có khoản tiền phạt chưa thanh toán (total_fines > 0).`
- **Description:**
```text
Mã yêu cầu: YC-14
Cụm chức năng: 03. Mượn sách & Hạn mức
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Chặn mượn sách mới khi độc giả đang có khoản tiền phạt chưa thanh toán (total_fines > 0).
Luật nghiệp vụ / Ngưỡng đo: Hiển thị thông báo yêu cầu thanh toán hết tiền phạt trước khi mượn.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 10: `YC-15` (Priority: `Medium`)
- **Summary:** `[YC-15] Tạo thông báo hệ thống (Notification) và hiển thị danh sách phiếu mượn tại trang /circulation/my-books/.`
- **Description:**
```text
Mã yêu cầu: YC-15
Cụm chức năng: 03. Mượn sách & Hạn mức
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Tạo thông báo hệ thống (Notification) và hiển thị danh sách phiếu mượn tại trang /circulation/my-books/.
Luật nghiệp vụ / Ngưỡng đo: Sắp xếp theo ngày mượn mới nhất kèm trạng thái Active/Overdue/Returned.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 11: `YC-31` (Priority: `High`)
- **Summary:** `[YC-31] An toàn bảo mật phiên & biểu mẫu: 100% endpoint thay đổi dữ liệu (POST borrow/return/renew/reserve/pay-fine) b`
- **Description:**
```text
Mã yêu cầu: YC-31
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Phi chức năng
Phát biểu chi tiết: An toàn bảo mật phiên & biểu mẫu: 100% endpoint thay đổi dữ liệu (POST borrow/return/renew/reserve/pay-fine) bắt buộc xác thực CSRF token và chống truy cập trái phép.
Luật nghiệp vụ / Ngưỡng đo: Request POST không có CSRF token hoặc chưa đăng nhập bị từ chối (HTTP 403 / Redirect 302).
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

### Story 12: `YC-32` (Priority: `High`)
- **Summary:** `[YC-32] Tính toàn vẹn giao dịch (Atomicity) và độ ổn định kiểm thử tự động: các thao tác mượn/trả dùng @transaction.at`
- **Description:**
```text
Mã yêu cầu: YC-32
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Phi chức năng
Phát biểu chi tiết: Tính toàn vẹn giao dịch (Atomicity) và độ ổn định kiểm thử tự động: các thao tác mượn/trả dùng @transaction.atomic; bộ 20 kịch bản Selenium POM chạy ổn định 100% qua các lượt hồi quy.
Luật nghiệp vụ / Ngưỡng đo: Không phát sinh bản ghi mồ côi khi lỗi; tỷ lệ pass hồi quy L2 đạt >= 95%.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Quang Bình (A48437)
```

---
## BƯỚC 2: Tự Import 25 Test Cases (TC-01..TC-10, TC-21..TC-32, TC-62..TC-64) vào AIO Tests
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`** ➔ bấm **`Import cases`** ➔ chọn **`CSV`**.
2. Chọn chế độ tạo mới (**Create New Cases**), chọn file **`2_AIO_Tests_1_Nguyen_Quang_Binh_A48437_25TC.csv`** trong thư mục này.
3. Ở bước **1. Field mapping**:
   - Ghép trùng tên các cột: `Case_ID` ➔ **Existing case ID** *(nếu báo bắt buộc)*, `Title`, `Description`, `Pre-condition`, `Folder`, `Priority`, `Type`, `Step`, `Data`, `Expected Result`.
   - **Lưu ý cột `Requirements`:** Cột này đang để trống (vì mã Story `DT02-xx` vừa tạo mới ở Bước 1), bạn **không cần map cột Requirements** lúc import.
4. Ở bước **2. Data mapping**: Chọn **`Functional`** cho ô Type ➔ bấm **Next** ➔ bấm **`Import`**.
5. **Gắn link Test Case với Story bạn vừa tạo ở Bước 1 (1 phút):** Trong tab `Cases`, mở từng ca (hoặc chọn nhóm ca cùng mã `YC-xx` ghi trong Description) ➔ mục **Requirements** ➔ tìm đúng mã Story `[YC-xx]` bạn vừa tạo ở Bước 1 để gắn link vào!

---
## BƯỚC 3: Tự Log 1 Bug (BUG-08) lên Jira Project DT02
Bấm nút xanh **`+ Create`** trên cùng ➔ Space: **`DT02`**, Work type: **`Bug`**, Assignee: **chính bạn**:

### 🐞 Bug 1: `BUG-08` (Phát hiện từ `TC-21, TC-12` — gắn link tới Story `YC-11, YC-06`)
- **Summary:** `[BUG-08] [Giao diện & Static JS] Vỡ thẻ phân trang Django trên /books/ và đặt sai đường dẫn tệp static/js/main.js gây lỗi 404`
- **Priority:** `High`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-08_Books_Pagination_Raw_Template_Tag.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-08 | Phát hiện từ Test Case: TC-12 | Vi phạm Yêu cầu: YC-06
Mức nghiêm trọng (Severity): Medium | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đăng nhập docgia01 -> mở trang /books/ (khi có > 8 đầu sách).
2. Cuộn xuống thanh phân trang cuối trang và mở DevTools Console khi bấm mượn sách.

Kết quả thực tế (Lượt L1):
Thanh phân trang hiện nguyên chuỗi code `{% elif num > page_obj.number|add:'-3' and num < page_obj.number|add: '3' %}` kèm hai nút trang `1`; file `/static/js/main.js` báo lỗi 404 làm vỡ hàm `showToast()`.

Kết quả mong đợi & Căn cứ:
Thanh phân trang hiển thị đúng các nút số trang sạch sẽ; tệp `/static/js/main.js` tải thành công HTTP 200 để hiển thị Toast khi mượn sách. Căn cứ: YC-06 & YC-11.

Nguyên nhân gốc trong mã nguồn:
templates/books/book_list.html dòng 111-112 ngắt dòng bên trong thẻ `{% elif ... %}` và dư dấu cách sau `add:`; tệp `main.js` bị đặt nhầm trong `static/css/js/main.js` thay vì `static/js/main.js`.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-08_Books_Pagination_Raw_Template_Tag.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-11, YC-06`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

---
## BƯỚC 4: Tự bấm chạy 25 Test Cases của bạn trong 2 Cycles
Vào **AIO Tests -> tab `Cycles`** (mở `Cycle 1 - L1 Baseline (v1.0)` và `Cycle 2 - L2 Regression (v1.1)` -> nếu chưa có ca của bạn thì bấm **`Add Cases`** lọc đúng tên bạn để thêm vào cả 2 Cycle):

### 1) Tại `Cycle 1 - L1 Baseline (v1.0)`:
- Lọc / chọn đúng **25 ca của bạn (TC-01..TC-10, TC-21..TC-32, TC-62..TC-64)** ➔ gán `Assigned To` cho bạn ➔ đổi hàng loạt từ `Not Run` sang **`Passed`**.
- Sau đó đổi riêng **1 ca lỗi** sau sang **`Failed`** và gắn mã Bug tương ứng vào ô **Defects**:
  * **`[TC-21]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-08] bạn vừa tạo ở Bước 3*

### 2) Tại `Cycle 2 - L2 Regression (v1.1)`:
- Chọn toàn bộ **25/25 ca của bạn (TC-01..TC-10, TC-21..TC-32, TC-62..TC-64)** ➔ chuyển tất cả sang **`Passed`** (100% đạt trên bản v1.1!).
