# HƯỚNG DẪN TỰ LÀM PHẦN VIỆC TRÊN JIRA & AIO TESTS (5–7 PHÚT)
**Thành viên:** Lê Xuân Ninh (A45988) — Thành viên Nhóm N05
**Cụm phụ trách:** 05. Gia hạn & Đặt trước (YC-20..25)
**Khối lượng của riêng bạn:** 6 Stories (YC-20..YC-25) | 12 Test Cases (TC-43..TC-54) | 4 Bug(s) (BUG-01, BUG-02, BUG-03, BUG-04)

> **QUAN TRỌNG:** Đăng nhập đúng **tài khoản Jira cá nhân của bạn** để toàn bộ Story, Test Case (`Created By`), Bug (`Reporter`) và kết quả chạy Cycle (`Executed By`) đều lưu dấu vết mang tên bạn!

## LINK TRUY CẬP NHANH
- **Jira Board Project DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
- **AIO Tests của DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06

---
## BƯỚC 1: Tự tạo 6 Stories (YC-20..YC-25) trên Jira Project DT02
- **Cách nhanh (nếu có nút Import CSV):** Vào `All work / Filters -> ... -> Import issues from CSV` chọn file **`1_Stories_4_Le_Xuan_Ninh_A45988_6YC.csv`**.
- **Cách chắc ăn 100% (ai cũng làm được):** Bấm nút xanh **`+ Create`** trên cùng ➔ chọn Space: **`DT02`**, Work type: **`Story`**, Assignee: **chính bạn** ➔ copy-paste lần lượt từng Story dưới đây (mất ~2 phút):

### Story 1: `YC-20` (Priority: `High`)
- **Summary:** `[YC-20] Gia hạn phiếu mượn đang Active hợp lệ: cộng thêm 7 ngày (MAX_RENEW_DAYS = 7) vào ngày hết hạn hiện tại.`
- **Description:**
```text
Mã yêu cầu: YC-20
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Gia hạn phiếu mượn đang Active hợp lệ: cộng thêm 7 ngày (MAX_RENEW_DAYS = 7) vào ngày hết hạn hiện tại.
Luật nghiệp vụ / Ngưỡng đo: Gửi thông báo xác nhận ngày hẹn trả mới cho độc giả.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Lê Xuân Ninh (A45988)
```

### Story 2: `YC-21` (Priority: `High`)
- **Summary:** `[YC-21] Giới hạn số lần gia hạn tối đa không vượt quá MAX_RENEWS = 2 lần cho mỗi phiếu mượn.`
- **Description:**
```text
Mã yêu cầu: YC-21
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Giới hạn số lần gia hạn tối đa không vượt quá MAX_RENEWS = 2 lần cho mỗi phiếu mượn.
Luật nghiệp vụ / Ngưỡng đo: Gia hạn lần 1 và lần 2 hợp lệ; từ chối từ lần gia hạn thứ 3 trở đi.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Lê Xuân Ninh (A45988)
```

### Story 3: `YC-22` (Priority: `High`)
- **Summary:** `[YC-22] Từ chối gia hạn khi đầu sách đó đang có độc giả khác Đặt trước ở trạng thái Pending.`
- **Description:**
```text
Mã yêu cầu: YC-22
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Từ chối gia hạn khi đầu sách đó đang có độc giả khác Đặt trước ở trạng thái Pending.
Luật nghiệp vụ / Ngưỡng đo: Ưu tiên luân chuyển sách cho người đang chờ trong danh sách Reservation.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Lê Xuân Ninh (A45988)
```

### Story 4: `YC-23` (Priority: `High`)
- **Summary:** `[YC-23] Từ chối gia hạn đối với phiếu mượn đã Quá hạn (Overdue hoặc due_date < today) hoặc đang có nợ phạt chưa thanh `
- **Description:**
```text
Mã yêu cầu: YC-23
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Từ chối gia hạn đối với phiếu mượn đã Quá hạn (Overdue hoặc due_date < today) hoặc đang có nợ phạt chưa thanh toán.
Luật nghiệp vụ / Ngưỡng đo: Bắt buộc trả sách và xử lý tiền phạt quá hạn, không cho gia hạn để xóa trạng thái quá hạn.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Lê Xuân Ninh (A45988)
```

### Story 5: `YC-24` (Priority: `High`)
- **Summary:** `[YC-24] Đặt trước đầu sách khi tất cả bản sao đã được mượn hết (available_copies = 0), thời hạn giữ chỗ 7 ngày.`
- **Description:**
```text
Mã yêu cầu: YC-24
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Đặt trước đầu sách khi tất cả bản sao đã được mượn hết (available_copies = 0), thời hạn giữ chỗ 7 ngày.
Luật nghiệp vụ / Ngưỡng đo: Chặn đặt trước khi sách còn bản sao Available, chặn đặt trùng Pending, và chặn người đang mượn cuốn sách đó tự đặt trước lại.
Mức tin cậy: Suy ra từ hành vi
Phụ trách: Lê Xuân Ninh (A45988)
```

### Story 6: `YC-25` (Priority: `Medium`)
- **Summary:** `[YC-25] Độc giả hủy yêu cầu đặt trước đang Pending trên Dashboard và hệ thống gửi thông báo khi sách đặt trước được tr`
- **Description:**
```text
Mã yêu cầu: YC-25
Cụm chức năng: 05. Gia hạn & Đặt trước
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Độc giả hủy yêu cầu đặt trước đang Pending trên Dashboard và hệ thống gửi thông báo khi sách đặt trước được trả về.
Luật nghiệp vụ / Ngưỡng đo: Trạng thái Reservation chuyển từ Pending sang Cancelled.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Lê Xuân Ninh (A45988)
```

---
## BƯỚC 2: Tự Import 12 Test Cases (TC-43..TC-54) vào AIO Tests
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`** ➔ bấm **`Import cases`** ➔ chọn **`CSV`**.
2. Chọn chế độ tạo mới (**Create New Cases**), chọn file **`2_AIO_Tests_4_Le_Xuan_Ninh_A45988_12TC.csv`** trong thư mục này.
3. Ở bước **1. Field mapping**:
   - Ghép trùng tên các cột: `Case_ID` ➔ **Existing case ID** *(nếu báo bắt buộc)*, `Title`, `Description`, `Pre-condition`, `Folder`, `Priority`, `Type`, `Step`, `Data`, `Expected Result`.
   - **Lưu ý cột `Requirements`:** Cột này đang để trống (vì mã Story `DT02-xx` vừa tạo mới ở Bước 1), bạn **không cần map cột Requirements** lúc import.
4. Ở bước **2. Data mapping**: Chọn **`Functional`** cho ô Type ➔ bấm **Next** ➔ bấm **`Import`**.
5. **Gắn link Test Case với Story bạn vừa tạo ở Bước 1 (1 phút):** Trong tab `Cases`, mở từng ca (hoặc chọn nhóm ca cùng mã `YC-xx` ghi trong Description) ➔ mục **Requirements** ➔ tìm đúng mã Story `[YC-xx]` bạn vừa tạo ở Bước 1 để gắn link vào!

---
## BƯỚC 3: Tự Log 4 Bug (BUG-01, BUG-02, BUG-03, BUG-04) lên Jira Project DT02
Bấm nút xanh **`+ Create`** trên cùng ➔ Space: **`DT02`**, Work type: **`Bug`**, Assignee: **chính bạn**:

### 🐞 Bug 1: `BUG-01` (Phát hiện từ `TC-46` — gắn link tới Story `YC-22`)
- **Summary:** `[BUG-01] [Gia hạn] Cho phép độc giả gia hạn sách đang có người khác Đặt trước (Pending Reservation)`
- **Priority:** `Highest`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-01_Renew_Allowed_When_Reserved_By_Another_Reader.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-01 | Phát hiện từ Test Case: TC-46 | Vi phạm Yêu cầu: YC-22
Mức nghiêm trọng (Severity): Critical | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đảm bảo docgia01 đang mượn cuốn 'Clean Code' và docgia03 đang có Reservation trạng thái Pending cho 'Clean Code'.
2. Đăng nhập docgia01 -> mở /circulation/my-books/.
3. Nhấn nút Renew trên dòng cuốn 'Clean Code'.

Kết quả thực tế (Lượt L1):
Hệ thống cho phép gia hạn thành công thêm 7 ngày, hiển thị thông báo xanh 'Book renewed successfully. New due date: ...' bất chấp đang có người xếp hàng đặt trước.

Kết quả mong đợi & Căn cứ:
Hệ thống phải từ chối gia hạn và thông báo sách đã có độc giả khác đặt trước. Căn cứ: YC-22 (Luật nghiệp vụ ưu tiên luân chuyển sách cho hàng đợi đặt trước).

Nguyên nhân gốc trong mã nguồn:
Hàm CirculationService.renew_book() (circulation/services.py) không truy vấn kiểm tra bảng Reservation với điều kiện book=loan.copy.book, status='Pending'.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-01_Renew_Allowed_When_Reserved_By_Another_Reader.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-22`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

### 🐞 Bug 2: `BUG-02` (Phát hiện từ `TC-45` — gắn link tới Story `YC-21`)
- **Summary:** `[BUG-02] [Gia hạn] Không kiểm tra giới hạn số lần gia hạn tối đa MAX_RENEWS = 2 (cho phép gia hạn vô hạn lần)`
- **Priority:** `High`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-02_Renew_Exceeds_Max_Renews_Limit.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-02 | Phát hiện từ Test Case: TC-45 | Vi phạm Yêu cầu: YC-21
Mức nghiêm trọng (Severity): High | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đăng nhập docgia01 -> mượn cuốn 'Agile Testing Condensed'.
2. Mở /circulation/my-books/ -> nhấn nút Renew liên tiếp 3 lần (vượt mốc MAX_RENEWS = 2).

Kết quả thực tế (Lượt L1):
Cả 3 lần bấm Renew (và các lần thứ 4, 5...) đều thành công, cộng dồn ngày hẹn trả vô thời hạn.

Kết quả mong đợi & Căn cứ:
Chỉ cho phép gia hạn tối đa 2 lần; lần bấm thứ 3 phải bị từ chối với thông báo đạt giới hạn. Căn cứ: YC-21 & hằng số CirculationService.MAX_RENEWS = 2 đã khai báo trong mã nguồn.

Nguyên nhân gốc trong mã nguồn:
Model Loan chưa lưu trường renew_count và hàm renew_book() bỏ quên bước so sánh số lần đã gia hạn với hằng số MAX_RENEWS = 2.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-02_Renew_Exceeds_Max_Renews_Limit.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-21`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

### 🐞 Bug 3: `BUG-03` (Phát hiện từ `TC-47` — gắn link tới Story `YC-23`)
- **Summary:** `[BUG-03] [Gia hạn & Tính phạt] Phiếu mượn đã Quá hạn (Overdue) bấm Renew được đổi thẳng về Active mà không bị tính phạt`
- **Priority:** `Highest`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-03_Overdue_Loan_Renewed_Without_Fine.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-03 | Phát hiện từ Test Case: TC-47 | Vi phạm Yêu cầu: YC-23
Mức nghiêm trọng (Severity): Critical | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đăng nhập docgia02 (đang giữ phiếu mượn 'Designing Data-Intensive Applications' quá hạn 4 ngày, status='Overdue').
2. Mở /circulation/my-books/ -> nhấn nút Renew.

Kết quả thực tế (Lượt L1):
Hệ thống cộng thêm 7 ngày vào hạn cũ và gán lại loan.status = 'Active', xóa mất trạng thái Overdue của phiếu mà không tạo khoản phạt nào.

Kết quả mong đợi & Căn cứ:
Phải từ chối gia hạn đối với phiếu mượn đã quá hạn (status='Overdue' hoặc due_date < today) và yêu cầu trả sách nộp phạt. Căn cứ: YC-23.

Nguyên nhân gốc trong mã nguồn:
Dòng 134 circulation/services.py viết `if loan.status not in ['Active', 'Overdue']` cho phép cả phiếu Overdue đi qua, trong khi fine_amount chỉ được tính khi gọi return_book().

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-03_Overdue_Loan_Renewed_Without_Fine.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-23`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

### 🐞 Bug 4: `BUG-04` (Phát hiện từ `TC-52` — gắn link tới Story `YC-24`)
- **Summary:** `[BUG-04] [Đặt trước] Cho phép độc giả tự Đặt trước (Reserve) chính cuốn sách mà bản thân đang mượn`
- **Priority:** `Medium`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-04_Borrower_Reserves_Own_Active_Book.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-04 | Phát hiện từ Test Case: TC-52 | Vi phạm Yêu cầu: YC-24
Mức nghiêm trọng (Severity): Medium | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. Đăng nhập docgia01 (đang giữ bản sao duy nhất của cuốn 'Clean Code' nên available_copies = 0).
2. Mở trang chi tiết cuốn 'Clean Code' -> nhấn nút 'Reserve this Book'.

Kết quả thực tế (Lượt L1):
Hệ thống tạo bản ghi Reservation Pending thành công và báo 'Successfully reserved Clean Code...' cho chính người đang cầm cuốn sách đó.

Kết quả mong đợi & Căn cứ:
Phải chặn không cho người đang có phiếu mượn Active/Overdue trên đầu sách đó tự đặt trước lại. Căn cứ: YC-24.

Nguyên nhân gốc trong mã nguồn:
Hàm CirculationService.reserve_book() chỉ kiểm tra trùng Reservation và available_copies mà không kiểm tra Loan đang mở của cùng user trên đầu sách đó.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-04_Borrower_Reserves_Own_Active_Book.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-24`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

---
## BƯỚC 4: Tự bấm chạy 12 Test Cases của bạn trong 2 Cycles
Vào **AIO Tests -> tab `Cycles`** (mở `Cycle 1 - L1 Baseline (v1.0)` và `Cycle 2 - L2 Regression (v1.1)` -> nếu chưa có ca của bạn thì bấm **`Add Cases`** lọc đúng tên bạn để thêm vào cả 2 Cycle):

### 1) Tại `Cycle 1 - L1 Baseline (v1.0)`:
- Lọc / chọn đúng **12 ca của bạn (TC-43..TC-54)** ➔ gán `Assigned To` cho bạn ➔ đổi hàng loạt từ `Not Run` sang **`Passed`**.
- Sau đó đổi riêng **4 ca lỗi** sau sang **`Failed`** và gắn mã Bug tương ứng vào ô **Defects**:
  * **`[TC-45]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-02] bạn vừa tạo ở Bước 3*
  * **`[TC-46]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-01] bạn vừa tạo ở Bước 3*
  * **`[TC-47]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-03] bạn vừa tạo ở Bước 3*
  * **`[TC-52]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-04] bạn vừa tạo ở Bước 3*

### 2) Tại `Cycle 2 - L2 Regression (v1.1)`:
- Chọn toàn bộ **12/12 ca của bạn (TC-43..TC-54)** ➔ chuyển tất cả sang **`Passed`** (100% đạt trên bản v1.1!).
