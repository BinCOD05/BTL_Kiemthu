# HƯỚNG DẪN TỰ LÀM PHẦN VIỆC TRÊN JIRA & AIO TESTS (5–7 PHÚT)
**Thành viên:** Nguyễn Nhất Duy (A48746) — Thành viên Nhóm N05
**Cụm phụ trách:** 04. Trả sách & Tính phạt quá hạn (YC-16..19) + Quản trị Sách & Độc giả (YC-26..27)
**Khối lượng của riêng bạn:** 6 Stories (YC-16..YC-19, YC-26..YC-27) | 13 Test Cases (TC-33..TC-42, TC-55..TC-57) | 2 Bug(s) (BUG-05, BUG-07)

> **QUAN TRỌNG:** Đăng nhập đúng **tài khoản Jira cá nhân của bạn** để toàn bộ Story, Test Case (`Created By`), Bug (`Reporter`) và kết quả chạy Cycle (`Executed By`) đều lưu dấu vết mang tên bạn!

## LINK TRUY CẬP NHANH
- **Jira Board Project DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
- **AIO Tests của DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06

---
## BƯỚC 1: Tự tạo 6 Stories (YC-16..YC-19, YC-26..YC-27) trên Jira Project DT02
- **Cách nhanh (nếu có nút Import CSV):** Vào `All work / Filters -> ... -> Import issues from CSV` chọn file **`1_Stories_3_Nguyen_Nhat_Duy_A48746_6YC.csv`**.
- **Cách chắc ăn 100% (ai cũng làm được):** Bấm nút xanh **`+ Create`** trên cùng ➔ chọn Space: **`DT02`**, Work type: **`Story`**, Assignee: **chính bạn** ➔ copy-paste lần lượt từng Story dưới đây (mất ~2 phút):

### Story 1: `YC-16` (Priority: `High`)
- **Summary:** `[YC-16] Trả sách trước hoặc đúng ngày hết hạn (return_date <= due_date): cập nhật phiếu sang Returned, không phát sinh`
- **Description:**
```text
Mã yêu cầu: YC-16
Cụm chức năng: 04. Trả sách & Tính phạt quá hạn
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Trả sách trước hoặc đúng ngày hết hạn (return_date <= due_date): cập nhật phiếu sang Returned, không phát sinh tiền phạt.
Luật nghiệp vụ / Ngưỡng đo: Bản sao trở lại Available (nếu không có đặt trước); available_copies tăng 1.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Nhất Duy (A48746)
```

### Story 2: `YC-17` (Priority: `High`)
- **Summary:** `[YC-17] Trả sách quá hạn (return_date > due_date): tự động tính tiền phạt = số ngày quá hạn × 5.00/ngày và tạo bản ghi`
- **Description:**
```text
Mã yêu cầu: YC-17
Cụm chức năng: 04. Trả sách & Tính phạt quá hạn
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Trả sách quá hạn (return_date > due_date): tự động tính tiền phạt = số ngày quá hạn × 5.00/ngày và tạo bản ghi Fine trạng thái Unpaid.
Luật nghiệp vụ / Ngưỡng đo: Cộng dồn số tiền phạt vào user.total_fines của độc giả.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Nguyễn Nhất Duy (A48746)
```

### Story 3: `YC-18` (Priority: `Medium`)
- **Summary:** `[YC-18] Ngăn chặn thao tác trả lại một phiếu mượn đã ở trạng thái Returned.`
- **Description:**
```text
Mã yêu cầu: YC-18
Cụm chức năng: 04. Trả sách & Tính phạt quá hạn
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Ngăn chặn thao tác trả lại một phiếu mượn đã ở trạng thái Returned.
Luật nghiệp vụ / Ngưỡng đo: Báo lỗi 'This book is already returned.' và không sinh bản ghi phạt trùng.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Nhất Duy (A48746)
```

### Story 4: `YC-19` (Priority: `High`)
- **Summary:** `[YC-19] Độc giả tra cứu lịch sử tiền phạt (/fines/) và thực hiện thanh toán khoản phạt (/circulation/pay-fine/<id>/).`
- **Description:**
```text
Mã yêu cầu: YC-19
Cụm chức năng: 04. Trả sách & Tính phạt quá hạn
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Độc giả tra cứu lịch sử tiền phạt (/fines/) và thực hiện thanh toán khoản phạt (/circulation/pay-fine/<id>/).
Luật nghiệp vụ / Ngưỡng đo: Sau khi thanh toán: Fine chuyển sang Paid, user.total_fines giảm tương ứng (không âm) và độc giả mượn sách lại được.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Nhất Duy (A48746)
```

### Story 5: `YC-26` (Priority: `Medium`)
- **Summary:** `[YC-26] Thủ thư/Admin thêm, sửa, xóa đầu sách, tác giả, thể loại, nhà xuất bản và tự động đồng bộ số lượng bản sao vật`
- **Description:**
```text
Mã yêu cầu: YC-26
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Thủ thư/Admin thêm, sửa, xóa đầu sách, tác giả, thể loại, nhà xuất bản và tự động đồng bộ số lượng bản sao vật lý.
Luật nghiệp vụ / Ngưỡng đo: Mã ISBN không trùng; tạo/xóa BookCopy đồng bộ với total_copies.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Nguyễn Nhất Duy (A48746)
```

### Story 6: `YC-27` (Priority: `High`)
- **Summary:** `[YC-27] Thủ thư quản lý hồ sơ độc giả (/readers/) và cập nhật hạn mức mượn (borrowing_limit phải là số nguyên dương >=`
- **Description:**
```text
Mã yêu cầu: YC-27
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Thủ thư quản lý hồ sơ độc giả (/readers/) và cập nhật hạn mức mượn (borrowing_limit phải là số nguyên dương >= 1).
Luật nghiệp vụ / Ngưỡng đo: Từ chối giá trị borrowing_limit <= 0 hoặc không phải số nguyên.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Nguyễn Nhất Duy (A48746)
```

---
## BƯỚC 2: Tự Import 13 Test Cases (TC-33..TC-42, TC-55..TC-57) vào AIO Tests
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`** ➔ bấm **`Import cases`** ➔ chọn **`CSV`**.
2. Chọn chế độ tạo mới (**Create New Cases**), chọn file **`2_AIO_Tests_3_Nguyen_Nhat_Duy_A48746_13TC.csv`** trong thư mục này.
3. Ở bước **1. Field mapping**:
   - Ghép trùng tên các cột: `Case_ID` ➔ **Existing case ID** *(nếu báo bắt buộc)*, `Title`, `Description`, `Pre-condition`, `Folder`, `Priority`, `Type`, `Step`, `Data`, `Expected Result`.
   - **Lưu ý cột `Requirements`:** Cột này đang để trống (vì mã Story `DT02-xx` vừa tạo mới ở Bước 1), bạn **không cần map cột Requirements** lúc import.
4. Ở bước **2. Data mapping**: Chọn **`Functional`** cho ô Type ➔ bấm **Next** ➔ bấm **`Import`**.
5. **Gắn link Test Case với Story bạn vừa tạo ở Bước 1 (1 phút):** Trong tab `Cases`, mở từng ca (hoặc chọn nhóm ca cùng mã `YC-xx` ghi trong Description) ➔ mục **Requirements** ➔ tìm đúng mã Story `[YC-xx]` bạn vừa tạo ở Bước 1 để gắn link vào!

---
## BƯỚC 3: Tự Log 2 Bug (BUG-05, BUG-07) lên Jira Project DT02
Bấm nút xanh **`+ Create`** trên cùng ➔ Space: **`DT02`**, Work type: **`Bug`**, Assignee: **chính bạn**:

### 🐞 Bug 1: `BUG-05` (Phát hiện từ `TC-38` — gắn link tới Story `YC-16`)
- **Summary:** `[BUG-05] [Trả sách & Hàng đợi] Khi trả sách đang có người Đặt trước, bản sao chuyển thẳng về Available thay vì giữ chỗ FIFO`
- **Priority:** `Low`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-05_Returned_Book_Not_Held_For_Reservation.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-05 | Phát hiện từ Test Case: TC-38 | Vi phạm Yêu cầu: YC-16
Mức nghiêm trọng (Severity): Medium | Trạng thái sau L2: Open (Deferred to v1.2)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. docgia01 đang mượn 'Clean Code', docgia03 đang có Reservation Pending.
2. docgia01 bấm Return trả sách.
3. Mở /books/ từ tài khoản docgia02 kiểm tra trạng thái cuốn 'Clean Code'.

Kết quả thực tế (Lượt L1):
Cuốn sách hiện Available (1) cho phép bất kỳ ai (docgia02) mượn tranh trước người đã đặt trước (docgia03), đồng thời gửi thông báo cho toàn bộ danh sách chờ cùng lúc.

Kết quả mong đợi & Căn cứ:
Nên chuyển bản sao sang trạng thái 'Reserved' gắn giữ chỗ cho người đầu tiên trong hàng đợi FIFO. Căn cứ: YC-16 & YC-24.

Nguyên nhân gốc trong mã nguồn:
Hàm return_book() gán cứng copy.status = 'Available' và lặp qua toàn bộ pending_reservations thay vì lấy phần tử đầu tiên theo thời gian đặt.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-05_Returned_Book_Not_Held_For_Reservation.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-16`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **To Do (GIỮ NGUYÊN TRẠNG THÁI TO DO / OPEN - dời sang v1.2)**.

### 🐞 Bug 2: `BUG-07` (Phát hiện từ `TC-57` — gắn link tới Story `YC-27`)
- **Summary:** `[BUG-07] [Quản lý Độc giả] Chức năng Edit Reader thiếu kiểm tra biên ở Server, cho phép lưu hạn mức mượn âm hoặc bằng 0`
- **Priority:** `Medium`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-07_Edit_Reader_Negative_Borrowing_Limit.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-07 | Phát hiện từ Test Case: TC-57 | Vi phạm Yêu cầu: YC-27
Mức nghiêm trọng (Severity): Medium | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đăng nhập thuthu -> vào /readers/ -> chọn Edit một độc giả.
2. Gửi request POST với borrowing_limit = -5 (hoặc 0).

Kết quả thực tế (Lượt L1):
Server lưu trực tiếp giá trị -5 vào trường reader.borrowing_limit trong CSDL và báo 'Reader updated successfully!'

Kết quả mong đợi & Căn cứ:
Server phải kiểm tra số nguyên dương (borrowing_limit >= 1), từ chối lưu và trả về thông báo lỗi hợp lệ. Căn cứ: YC-27.

Nguyên nhân gốc trong mã nguồn:
Hàm edit_reader() trong users/views.py dòng 247 gán thẳng `request.POST.get('borrowing_limit', 5)` mà không ép kiểu int và kiểm tra miền giá trị >= 1.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-07_Edit_Reader_Negative_Borrowing_Limit.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-27`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

---
## BƯỚC 4: Tự bấm chạy 13 Test Cases của bạn trong 2 Cycles
Vào **AIO Tests -> tab `Cycles`** (mở `Cycle 1 - L1 Baseline (v1.0)` và `Cycle 2 - L2 Regression (v1.1)` -> nếu chưa có ca của bạn thì bấm **`Add Cases`** lọc đúng tên bạn để thêm vào cả 2 Cycle):

### 1) Tại `Cycle 1 - L1 Baseline (v1.0)`:
- Lọc / chọn đúng **13 ca của bạn (TC-33..TC-42, TC-55..TC-57)** ➔ gán `Assigned To` cho bạn ➔ đổi hàng loạt từ `Not Run` sang **`Passed`**.
- Sau đó đổi riêng **2 ca lỗi** sau sang **`Failed`** và gắn mã Bug tương ứng vào ô **Defects**:
  * **`[TC-38]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-05] bạn vừa tạo ở Bước 3*
  * **`[TC-57]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-07] bạn vừa tạo ở Bước 3*

### 2) Tại `Cycle 2 - L2 Regression (v1.1)`:
- Chọn 13 ca của bạn chuyển sang **`Passed`**, riêng **`[TC-38]`**: Giữ trạng thái Failed ở Cycle 2 và gắn mã Bug [BUG-05] (vì BUG-05 để Open sang v1.2); 12 ca còn lại đánh Passed!
