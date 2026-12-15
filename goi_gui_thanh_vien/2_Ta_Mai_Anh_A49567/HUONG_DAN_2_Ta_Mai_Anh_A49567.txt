# HƯỚNG DẪN TỰ LÀM PHẦN VIỆC TRÊN JIRA & AIO TESTS (5–7 PHÚT)
**Thành viên:** Tạ Mai Anh (A49567) — Thành viên Nhóm N05
**Cụm phụ trách:** 02. Danh mục & Tìm kiếm sách (YC-06..10) + Thống kê Dashboard (YC-28) + Hiệu năng Phi chức năng (YC-29..30)
**Khối lượng của riêng bạn:** 8 Stories (YC-06..YC-10, YC-28..YC-30) | 14 Test Cases (TC-11..TC-20, TC-58..TC-61) | 1 Bug(s) (BUG-06)

> **QUAN TRỌNG:** Đăng nhập đúng **tài khoản Jira cá nhân của bạn** để toàn bộ Story, Test Case (`Created By`), Bug (`Reporter`) và kết quả chạy Cycle (`Executed By`) đều lưu dấu vết mang tên bạn!

## LINK TRUY CẬP NHANH
- **Jira Board Project DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
- **AIO Tests của DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06

---
## BƯỚC 1: Tự tạo 8 Stories (YC-06..YC-10, YC-28..YC-30) trên Jira Project DT02
- **Cách nhanh (nếu có nút Import CSV):** Vào `All work / Filters -> ... -> Import issues from CSV` chọn file **`1_Stories_2_Ta_Mai_Anh_A49567_8YC.csv`**.
- **Cách chắc ăn 100% (ai cũng làm được):** Bấm nút xanh **`+ Create`** trên cùng ➔ chọn Space: **`DT02`**, Work type: **`Story`**, Assignee: **chính bạn** ➔ copy-paste lần lượt từng Story dưới đây (mất ~2 phút):

### Story 1: `YC-06` (Priority: `High`)
- **Summary:** `[YC-06] Hiển thị danh mục sách (/books/) kèm trạng thái còn bản sao (Available) hoặc hết sách (Not Available) và phân `
- **Description:**
```text
Mã yêu cầu: YC-06
Cụm chức năng: 02. Danh mục & Tìm kiếm sách
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Hiển thị danh mục sách (/books/) kèm trạng thái còn bản sao (Available) hoặc hết sách (Not Available) và phân trang 8 đầu sách/trang.
Luật nghiệp vụ / Ngưỡng đo: Thanh phân trang hiển thị đúng số trang, Previous/Next không lỗi HTML/template.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 2: `YC-07` (Priority: `High`)
- **Summary:** `[YC-07] Tìm kiếm trực tiếp (Live AJAX & URL query) đầu sách theo tiêu đề, tên tác giả hoặc mã ISBN.`
- **Description:**
```text
Mã yêu cầu: YC-07
Cụm chức năng: 02. Danh mục & Tìm kiếm sách
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Tìm kiếm trực tiếp (Live AJAX & URL query) đầu sách theo tiêu đề, tên tác giả hoặc mã ISBN.
Luật nghiệp vụ / Ngưỡng đo: Không phân biệt hoa thường; không khớp hiển thị thông báo rỗng rõ ràng.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 3: `YC-08` (Priority: `Medium`)
- **Summary:** `[YC-08] Lọc danh sách sách theo Thể loại (Category) và sắp xếp theo Tiêu đề A-Z, Z-A, Số bản sao sẵn có, Mới nhất.`
- **Description:**
```text
Mã yêu cầu: YC-08
Cụm chức năng: 02. Danh mục & Tìm kiếm sách
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Lọc danh sách sách theo Thể loại (Category) và sắp xếp theo Tiêu đề A-Z, Z-A, Số bản sao sẵn có, Mới nhất.
Luật nghiệp vụ / Ngưỡng đo: Kết hợp đồng thời từ khóa tìm kiếm, thể loại và thứ tự sắp xếp.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 4: `YC-09` (Priority: `High`)
- **Summary:** `[YC-09] Xem trang chi tiết đầu sách (/books/<id>/) gồm thông tin xuất bản, số bản sao khả dụng, sách cùng thể loại và `
- **Description:**
```text
Mã yêu cầu: YC-09
Cụm chức năng: 02. Danh mục & Tìm kiếm sách
Loại yêu cầu: Chức năng
Phát biểu chi tiết: Xem trang chi tiết đầu sách (/books/<id>/) gồm thông tin xuất bản, số bản sao khả dụng, sách cùng thể loại và danh sách đánh giá.
Luật nghiệp vụ / Ngưỡng đo: Hiển thị nút Borrow khi available_copies > 0; hiển thị nút Reserve khi available_copies = 0.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 5: `YC-10` (Priority: `Medium`)
- **Summary:** `[YC-10] Độc giả gửi, cập nhật hoặc xóa đánh giá sao (1 đến 5 sao) và tính lại điểm đánh giá trung bình chính xác.`
- **Description:**
```text
Mã yêu cầu: YC-10
Cụm chức năng: 02. Danh mục & Tìm kiếm sách
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Độc giả gửi, cập nhật hoặc xóa đánh giá sao (1 đến 5 sao) và tính lại điểm đánh giá trung bình chính xác.
Luật nghiệp vụ / Ngưỡng đo: Điểm sao hợp lệ là số nguyên [1..5]; mỗi độc giả tối đa 1 đánh giá/đầu sách.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 6: `YC-28` (Priority: `High`)
- **Summary:** `[YC-28] Staff Dashboard & Reader Dashboard thống kê chính xác tổng sách, bản sao sẵn có, tổng tiền phạt treo và tổng s`
- **Description:**
```text
Mã yêu cầu: YC-28
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Luật nghiệp vụ
Phát biểu chi tiết: Staff Dashboard & Reader Dashboard thống kê chính xác tổng sách, bản sao sẵn có, tổng tiền phạt treo và tổng số sách quá hạn (bao gồm cả trạng thái Overdue và Active quá hạn).
Luật nghiệp vụ / Ngưỡng đo: Số liệu thẻ Overdue Books khớp 100% với số phiếu quá hạn thực tế trong CSDL; xuất được 3 báo cáo Excel (.xlsx).
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 7: `YC-29` (Priority: `Medium`)
- **Summary:** `[YC-29] Hiệu năng tải trang Danh mục sách (/books/) và Dashboard hoàn tất phản hồi HTTP < 1.5 giây với bộ dữ liệu thử `
- **Description:**
```text
Mã yêu cầu: YC-29
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Phi chức năng
Phát biểu chi tiết: Hiệu năng tải trang Danh mục sách (/books/) và Dashboard hoàn tất phản hồi HTTP < 1.5 giây với bộ dữ liệu thử nghiệm tiêu chuẩn trên mạng nội bộ.
Luật nghiệp vụ / Ngưỡng đo: Thời gian phản hồi đo trung vị qua 10 lần tải liên tiếp < 1500ms.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

### Story 8: `YC-30` (Priority: `Medium`)
- **Summary:** `[YC-30] Hiệu năng API tìm kiếm trực tiếp (/books/live-search/) trả về JSON hợp lệ trong vòng < 500ms.`
- **Description:**
```text
Mã yêu cầu: YC-30
Cụm chức năng: 06. Quản trị Thủ thư & Phi chức năng
Loại yêu cầu: Phi chức năng
Phát biểu chi tiết: Hiệu năng API tìm kiếm trực tiếp (/books/live-search/) trả về JSON hợp lệ trong vòng < 500ms.
Luật nghiệp vụ / Ngưỡng đo: Mã phản hồi HTTP 200, Content-Type application/json, độ trễ < 500ms.
Mức tin cậy: Đã kiểm chứng
Phụ trách: Tạ Mai Anh (A49567)
```

---
## BƯỚC 2: Tự Import 14 Test Cases (TC-11..TC-20, TC-58..TC-61) vào AIO Tests
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`** ➔ bấm **`Import cases`** ➔ chọn **`CSV`**.
2. Chọn chế độ tạo mới (**Create New Cases**), chọn file **`2_AIO_Tests_2_Ta_Mai_Anh_A49567_14TC.csv`** trong thư mục này.
3. Ở bước **1. Field mapping**:
   - Ghép trùng tên các cột: `Case_ID` ➔ **Existing case ID** *(nếu báo bắt buộc)*, `Title`, `Description`, `Pre-condition`, `Folder`, `Priority`, `Type`, `Step`, `Data`, `Expected Result`.
   - **Lưu ý cột `Requirements`:** Cột này đang để trống (vì mã Story `DT02-xx` vừa tạo mới ở Bước 1), bạn **không cần map cột Requirements** lúc import.
4. Ở bước **2. Data mapping**: Chọn **`Functional`** cho ô Type ➔ bấm **Next** ➔ bấm **`Import`**.
5. **Gắn link Test Case với Story bạn vừa tạo ở Bước 1 (1 phút):** Trong tab `Cases`, mở từng ca (hoặc chọn nhóm ca cùng mã `YC-xx` ghi trong Description) ➔ mục **Requirements** ➔ tìm đúng mã Story `[YC-xx]` bạn vừa tạo ở Bước 1 để gắn link vào!

---
## BƯỚC 3: Tự Log 1 Bug (BUG-06) lên Jira Project DT02
Bấm nút xanh **`+ Create`** trên cùng ➔ Space: **`DT02`**, Work type: **`Bug`**, Assignee: **chính bạn**:

### 🐞 Bug 1: `BUG-06` (Phát hiện từ `TC-58` — gắn link tới Story `YC-28`)
- **Summary:** `[BUG-06] [Thống kê Dashboard] Thẻ 'Overdue Books' trên Staff Dashboard & Reader Dashboard hiển thị 0 dù có sách trạng thái Overdue`
- **Priority:** `High`
- **Attachment (Ảnh bằng chứng):** Kéo thả file **`BUG-06_Staff_Dashboard_Overdue_Count_Zero.png`** (có sẵn trong thư mục này!) vào ô Attachment.
- **Description:**
```text
Mã lỗi: BUG-06 | Phát hiện từ Test Case: TC-58 | Vi phạm Yêu cầu: YC-28
Mức nghiêm trọng (Severity): High | Trạng thái sau L2: Closed (Fixed in v1.1)
Môi trường: Windows 11, Chrome 158, Python 3.13, Django 6.0.8 (Baseline v1.0)

Các bước tái hiện:
1. CSDL có phiếu mượn quá hạn 4 ngày của docgia02 với status='Overdue'.
2. Đăng nhập thuthu -> mở /staff-dashboard/ quan sát thẻ đỏ 'Overdue Books'.

Kết quả thực tế (Lượt L1):
Thẻ 'Overdue Books' hiển thị giá trị 0, làm sai lệch số liệu giám sát sách quá hạn của Thủ thư.

Kết quả mong đợi & Căn cứ:
Phải đếm đầy đủ cả các phiếu có status='Overdue' lẫn các phiếu status='Active' có due_date < today (kết quả đúng = 1). Căn cứ: YC-28.

Nguyên nhân gốc trong mã nguồn:
users/views.py dòng 94 & 157 chỉ lọc `Loan.objects.filter(status='Active', due_date__lt=today)` nên bỏ sót toàn bộ bản ghi đã chuyển status sang 'Overdue'.

Tệp ảnh bằng chứng đính kèm: evidence/anh/BUG-06_Staff_Dashboard_Overdue_Count_Zero.png
```
- **Sau khi bấm Create tạo Bug:**
  1. Mở Bug vừa tạo ➔ bấm **`Link work item`** (`relates to`) ➔ tìm chọn đúng Story **`YC-28`** vừa tạo ở Bước 1.
  2. Đổi trạng thái (Status) của Bug thành: **Done**.

---
## BƯỚC 4: Tự bấm chạy 14 Test Cases của bạn trong 2 Cycles
Vào **AIO Tests -> tab `Cycles`** (mở `Cycle 1 - L1 Baseline (v1.0)` và `Cycle 2 - L2 Regression (v1.1)` -> nếu chưa có ca của bạn thì bấm **`Add Cases`** lọc đúng tên bạn để thêm vào cả 2 Cycle):

### 1) Tại `Cycle 1 - L1 Baseline (v1.0)`:
- Lọc / chọn đúng **14 ca của bạn (TC-11..TC-20, TC-58..TC-61)** ➔ gán `Assigned To` cho bạn ➔ đổi hàng loạt từ `Not Run` sang **`Passed`**.
- Sau đó đổi riêng **2 ca lỗi** sau sang **`Failed`** và gắn mã Bug tương ứng vào ô **Defects**:
  * **`[TC-58]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-06] bạn vừa tạo ở Bước 3*
  * **`[TC-12]`** ➔ **`Failed`** | Defects: *Gắn mã Bug [BUG-08] (nhóm trưởng Bình đã tạo cho lỗi phân trang /books/ & JS)*

### 2) Tại `Cycle 2 - L2 Regression (v1.1)`:
- Chọn toàn bộ **14/14 ca của bạn (TC-11..TC-20, TC-58..TC-61)** ➔ chuyển tất cả sang **`Passed`** (100% đạt trên bản v1.1!).
