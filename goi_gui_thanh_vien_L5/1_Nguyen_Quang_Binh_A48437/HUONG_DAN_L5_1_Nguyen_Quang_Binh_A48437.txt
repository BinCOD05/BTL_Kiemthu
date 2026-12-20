# HƯỚNG DẪN CHẠY LƯỢT L5 TRÊN JIRA & AIO TESTS (BẢN UI 136 CA)
**Thành viên:** Nguyễn Quang Bình (A48437) — Trưởng nhóm Nhóm N05  
**Mã phân công:** `TV1` (tag trong AIO)  
**Phạm vi:** M1. Tài khoản & Đăng nhập, M3. Mượn sách, M6. Quản trị, phân quyền & phi chức năng  
**Khối lượng của riêng bạn:** 34 Test Cases (TC-01..TC-10, TC-21..TC-32, TC-62..TC-64, TC-83..TC-89, TC-129..TC-130) | 15 Story liên quan | 3 ca E2E | 7 ca có script Selenium  
**Cycle chạy:** `DT02-CY-6` — *L5 – UI Regression 136 TC (v1.1)*

> **QUAN TRỌNG:** Đăng nhập đúng **tài khoản Jira cá nhân của bạn** để Test Case (`Created By`), kết quả chạy (`Executed By`) và liên kết Bug đều mang tên bạn. Không dùng chung tài khoản.

> **Khác với gói cũ:** lần này **không tạo Story và không log lại Bug cũ** — tất cả Story (46) và Bug (24) đã có sẵn trên Jira với mã thật `DT02-41..DT02-110`. Việc của bạn chỉ là: nạp ca kiểm thử → đưa vào Cycle L5 → chạy qua giao diện → ghi kết quả → liên kết Bug.

## LINK TRUY CẬP NHANH
- **Jira Board Project DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38
- **AIO Tests của DT02:** https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/apps/c26d62cc-e411-43f4-b971-d9426e75eb4c/96c07964-d01a-4cc4-99c6-96ded8340f06
- **Ứng dụng cần kiểm thử (chạy trên máy bạn):** http://127.0.0.1:8000/
- **Django Admin (chỉ dùng để chuẩn bị dữ liệu, không dùng trong bước kiểm thử):** http://127.0.0.1:8000/admin/

---
## BƯỚC 0: Dựng môi trường sạch (3 phút, làm 1 lần trước khi chạy)
Mở PowerShell tại thư mục gốc `BTL_Nhom05_DT02`:
```powershell
git checkout v1.1-fixed          # bản cần kiểm thử ở lượt L5
py -3.13 -m venv .venv           # bỏ qua nếu đã có .venv
.\.venv\Scripts\pip install -r sut\requirements.txt
cd sut
..\.venv\Scripts\python manage.py migrate
..\.venv\Scripts\python seed_demo_data.py
..\.venv\Scripts\python manage.py runserver 127.0.0.1:8000
```
**Tài khoản mẫu sau khi seed:** `admin / Admin@12345` · `thuthu / ThuThu@12345` · `docgia01`, `docgia02`, `docgia03` / `DocGia@12345`.  
Trạng thái có sẵn: docgia01 đang mượn bản duy nhất của *Clean Code* (còn 5 ngày); docgia02 có 1 phiếu quá hạn 4 ngày (DDIA); docgia03 nợ phạt 25 và đang đặt trước *Clean Code*.

**Trả về trạng thái ban đầu giữa các ca** (ca trước làm thay đổi dữ liệu, ví dụ đã trả sách, đã đăng ký `sv_test01`): dừng server (`Ctrl+C`) rồi chạy
```powershell
Copy-Item db_baseline_seed.sqlite3 db.sqlite3 -Force
..\.venv\Scripts\python manage.py runserver 127.0.0.1:8000
```
File `db_baseline_seed.sqlite3` do `seed_demo_data.py` tự sinh ra, nên khôi phục mất vài giây.

---
## BƯỚC 1: Nạp 34 Test Cases của bạn vào AIO Tests (3 phút)
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`**. Ở cây thư mục bên trái, nếu chưa có thư mục **`UI_v3`** thì bấm **+** tạo thư mục tên `UI_v3` (người đầu tiên làm sẽ tạo, người sau dùng lại).
2. Bấm **`Import cases`** ➔ chọn **`CSV`** ➔ chế độ tạo mới (**Create New Cases**) ➔ chọn file
   **`1_AIO_Cases_1_Nguyen_Quang_Binh_A48437_34TC.csv`** trong thư mục này. Thư mục đích: **`UI_v3`**.
3. File dùng định dạng **nhiều dòng cho một ca** (mỗi bước một dòng; dòng tiếp theo để trống cột Title nghĩa là bước tiếp của ca phía trên). Nếu AIO hỏi cách nhận biết ca mới, chọn theo cột **`Title`** (hoặc `Test Key`).
4. Ở bước **Field mapping**, ghép cột như sau:

| Cột trong file | Trường AIO |
|---|---|
| `Title` | Title |
| `Preconditions` | Pre-condition |
| `Priority` | Priority |
| `Test Steps` | Step |
| `Data for Steps` | Data |
| `Expected Results` | Expected Result |
| `Jira Story ID` | **Requirements** (mã DT02-xx thật, giờ đã map được) |
| `Test Type` | Type |
| `Component` | Components |
| `Release` | Releases (bỏ qua nếu AIO báo chưa có release) |
| `Test Case Status` | Status |
| `Tags` | Tags |
| `Automation Status` | Automation status |
| `Automation Key` | Automation key |
| `Test Key` | Không map (chỉ để đối chiếu với hồ sơ) |
| `Creator` | Không map (AIO tự ghi người import) |
| `Người thực hiện` | Không map — AIO tự đặt **Owner** = người import (chính bạn). Cột này để đối chiếu với hồ sơ. |

5. Ở bước **Data mapping**: Type ➔ `Functional`, Status ➔ `Published`, Priority giữ nguyên (`High/Medium/Low`) ➔ **Next** ➔ **Import**.
6. **Kiểm tra nhanh:** trong thư mục `UI_v3` lọc Tag `TV1` phải ra đúng **34 ca**, tiêu đề có tiền tố `[TC-xx]` như bộ cũ, mỗi ca **3 bước**, cột Requirements hiện mã Story `DT02-xx`. Nếu ca nào thiếu Requirements, mở ca ➔ mục **Requirements** ➔ tìm mã Story theo bảng ở Phụ lục A.

> Ca cũ (bản v2 có bước gọi API) trong các thư mục khác **giữ nguyên, không xóa** — đó là lịch sử chạy L1/L2/L3.

---
## BƯỚC 2: Đưa ca của bạn vào Cycle `DT02-CY-6` (1 phút)
1. AIO ➔ tab **`Cycles`** ➔ mở **`DT02-CY-6` – L5 – UI Regression 136 TC (v1.1)** (Cycle này đã được tạo sẵn, đang rỗng).
2. Tab **`Cases`** của Cycle ➔ bấm **`Add cases`** ➔ chọn thư mục `UI_v3` ➔ lọc Tag `TV1` ➔ tick chọn tất cả 34 ca ➔ **Add**.
3. **Gán tên người thực hiện (như lượt cũ):** vẫn ở Cycle, lọc Tag `TV1` ➔ tick chọn cả 34 ca ➔ thao tác hàng loạt **Assign / `Assigned To`** ➔ chọn **Nguyễn Quang Bình** (tài khoản Jira của bạn). Khi bạn chạy, AIO tự ghi **Executed By** là bạn.
4. Kiểm tra: số ca trong Cycle tăng thêm đúng 34, cột Assigned To đều là tên bạn. Không thêm ca của người khác.

---
## BƯỚC 3: Chạy từng ca qua giao diện và ghi kết quả (phần chính)
1. Trong Cycle `DT02-CY-6` ➔ tab **`Execution`** ➔ bấm vào ca ➔ màn hình chạy hiện 3 bước.
2. Làm đúng thao tác ở cột **Step** với dữ liệu ở cột **Data**, chỉ dùng chuột/bàn phím trên giao diện web (**không gõ URL tắt, không gọi API**).
3. So với **Expected Result**: đúng ➔ đánh dấu bước **Passed**; sai ➔ **Failed** và ghi vào ô **Actual Result** điều bạn thấy (chép nguyên văn thông báo lỗi).
4. Bước bị Failed: chụp màn hình (`Win+Shift+S`) ➔ dán vào ô **Attachments** của bước. Đặt tên ảnh theo mẫu `L5_TC-xx_buocN.png` nếu lưu ra file.
5. Trạng thái ca: AIO tự gộp từ trạng thái các bước. Nếu không chạy được vì thiếu dữ liệu/ứng dụng lỗi chặn ➔ chọn **Blocked** và ghi lý do.
6. Sau mỗi ca có ghi dữ liệu (mượn, trả, xóa, đăng ký…), **khôi phục CSDL** như ở Bước 0 trước khi sang ca sau, để kết quả không phụ thuộc thứ tự chạy.
7. Ghi song song vào file **`2_Phieu_Ket_Qua_L5_1_Nguyen_Quang_Binh_A48437.csv`** (mở bằng Excel): cột *Người thực hiện* đã điền sẵn tên bạn; bạn điền *Ngày chạy*, *Kết quả L5*, *Kết quả thực tế*, *Bug đã liên kết*, *Ảnh bằng chứng*. Trưởng nhóm chép vào sheet kết quả chạy của hồ sơ (cột Người chạy).

> **7 ca có script Selenium** (TC-05, TC-06, TC-07, TC-09, TC-21, TC-26, TC-28): vẫn chạy tay theo các bước để lấy kết quả L5. Nếu muốn chạy thêm script làm bằng chứng: `.\.venv\Scripts\pytest tests\selenium_e2e -k "test_library_e2e_pom.py::test_tc02_login_valid_librarian_redirects_staff_dashboard or test_library_e2e_pom.py::test_tc03_login_valid_reader_redirects_reader_dashboard or test_library_e2e_pom.py::test_tc04_login_invalid_credentials_rejected or test_library_e2e_pom.py::test_tc05_rbac_reader_blocked_from_staff_pages or test_library_e2e_pom.py::test_tc08_borrow_available_book_updates_my_books or test_library_e2e_pom.py::test_tc10_borrow_enforces_reader_borrowing_limit_boundary or test_library_e2e_pom.py::test_tc09_borrow_blocked_when_unpaid_fines_exist" -v` (server phải đang chạy). Ghi kết quả script vào cột Ghi chú, không thay cho kết quả chạy tay.

> **Ca E2E** (TC-30, TC-129, TC-130): mỗi ca đi trọn một luồng nghiệp vụ qua nhiều vai (độc giả ↔ thủ thư). Mở 2 trình duyệt (hoặc 1 cửa sổ thường + 1 cửa sổ ẩn danh) để đăng nhập 2 vai cùng lúc. E2E là **phạm vi kiểm thử từ đầu đến cuối**, chạy tay vẫn là E2E.

---
## BƯỚC 4: Ca Failed ➔ liên kết Bug (1 phút / ca)
1. Tra **Phụ lục A**, cột *Bug có sẵn*: nếu hiện tượng bạn thấy **trùng mô tả** Bug đó ➔ trong màn hình chạy ca bấm **`Defects`** (biểu tượng con bọ) ➔ **Link existing** ➔ gõ mã `DT02-xx` ➔ chọn. Bug đang **To Do** là lỗi đã biết, còn mở trên v1.1 nên Fail là đúng dự kiến.
2. Nếu Bug cũ đã **Done** mà ca vẫn Fail (lỗi tái xuất hiện) ➔ vẫn link Bug đó, rồi báo trưởng nhóm để chuyển Bug về **To Do** kèm bình luận "Tái hiện ở L5, TC-xx".
3. Nếu là lỗi **mới** chưa có Bug: bấm **`+ Create`** ➔ Space `DT02`, Work type **Bug**, Assignee **chính bạn**, rồi điền theo mẫu dưới. **Nhắn trưởng nhóm để lấy số BUG tiếp theo** (hiện cao nhất là BUG-24) tránh trùng số.
```text
Summary: [BUG-xx] [<Cụm chức năng>] <Hiện tượng sai, viết ngắn>
Mã lỗi: BUG-xx | Phát hiện từ Test Case: TC-xx | Vi phạm Yêu cầu: YC-xx
Mức nghiêm trọng (Severity): <Critical/Major/Minor> | Lượt phát hiện: L5 (v1.1-fixed)
Môi trường: Windows 11, Chrome, Python 3.13, Django (v1.1-fixed), dữ liệu seed_demo_data.py

Các bước tái hiện:
1. ...
2. ...
3. ...
Kết quả mong đợi: <chép từ Expected Result của ca>
Kết quả thực tế: <điều bạn thấy, chép nguyên văn thông báo>
```
   Đính kèm ảnh ➔ **Create** ➔ mở Bug vừa tạo ➔ **Link work item** ➔ kiểu **relates to** ➔ Story `DT02-xx` của ca ➔ quay lại màn hình chạy ca và **Link existing** Bug đó.

---
## BƯỚC 5: Báo cáo về nhóm
- Khi xong cả 34 ca: chụp màn hình tab **Execution** của Cycle lọc Tag `TV1` (thấy cột trạng thái) và gửi kèm file `2_Phieu_Ket_Qua_L5_1_Nguyen_Quang_Binh_A48437.csv` đã điền vào nhóm.
- Trưởng nhóm tổng hợp 4 phiếu vào hồ sơ `docs\DT02_BoTestCase_UI_ChuanLongChau_136TC.xlsx` và xuất báo cáo Cycle L5.

---
## PHỤ LỤC A — 34 ca của bạn và Bug để liên kết khi Fail

| TC | Tiêu đề | YC | Story Jira | Ưu tiên | Kỹ thuật | Bug có sẵn (trạng thái) |
|---|---|---|---|---|---|---|
| TC-01 | Đăng ký tài khoản Độc giả mới thành công với dữ liệu hợp lệ | YC-01 | DT02-41 | High | EP | — |
| TC-02 | Đăng ký thất bại khi trùng Username đã tồn tại | YC-01 | DT02-41 | Medium | EP | — |
| TC-03 | Đăng ký thất bại khi trùng Email đã tồn tại | YC-01 | DT02-41 | Medium | EP | — |
| TC-04 | Kiểm tra biên độ dài mật khẩu quá ngắn (7 ký tự < ngưỡng 8) | YC-01 | DT02-41 | Medium | BVA | — |
| TC-05 | Đăng nhập hợp lệ vai Thủ thư điều hướng vào Staff Dashboard | YC-02 | DT02-42 | High | EP | — |
| TC-06 | Đăng nhập hợp lệ vai Độc giả điều hướng vào Reader Dashboard | YC-02 | DT02-42 | High | EP | — |
| TC-07 | Đăng nhập thất bại khi nhập sai mật khẩu | YC-02 | DT02-42 | High | EP | — |
| TC-08 | Đăng xuất xóa phiên làm việc và chặn truy cập ngược | YC-03 | DT02-43 | Medium | ST | — |
| TC-09 | Kiểm tra phân quyền RBAC: Độc giả không có lối vào các trang quản trị của Thủ thư | YC-04 | DT02-44 | High | EP | — |
| TC-10 | Độc giả cập nhật hồ sơ cá nhân và tải thẻ thư viện PDF | YC-05 | DT02-45 | Low | EP | — |
| TC-21 | Độc giả mượn bản sao Available thành công và giảm tồn kho đi 1 | YC-11 | DT02-46 | High | EP | BUG-20 = DT02-101 (To Do) |
| TC-22 | Từ chối mượn bản sao vừa bị người khác mượn (Issued) | YC-12 | DT02-47 | High | EP | — |
| TC-23 | Từ chối mượn bản sao đang ở trạng thái Damaged hoặc Lost | YC-12 | DT02-47 | Medium | EP | — |
| TC-24 | Kiểm tra biên hạn mức mượn: Mượn cuốn thứ 2 (ngay dưới biên limit=3) | YC-13 | DT02-48 | High | BVA | — |
| TC-25 | Kiểm tra biên hạn mức mượn: Mượn cuốn thứ 3 (chạm đúng mốc biên limit=3) | YC-13 | DT02-48 | High | BVA | — |
| TC-26 | Kiểm tra biên hạn mức mượn: Từ chối mượn cuốn thứ 4 (vượt biên limit=3) | YC-13 | DT02-48 | High | BVA | — |
| TC-27 | Hạn mức mượn tính gộp cả sách Active lẫn sách đang Overdue | YC-13 | DT02-48 | High | DT | — |
| TC-28 | Chặn mượn sách mới khi độc giả đang có tiền phạt chưa thanh toán (total_fines > 0) | YC-14 | DT02-49 | High | DT | — |
| TC-29 | Cho phép mượn sách trở lại ngay sau khi độc giả thanh toán hết tiền phạt (total_fines = 0) | YC-14 | DT02-49 | High | ST | — |
| TC-30 | [E2E] Luồng mượn trọn vẹn: Tìm sách -> Mượn -> Kiểm tra hạn trả 14 ngày trên My Books, Dashboard và thông báo | YC-11 | DT02-46 | Medium | UC | BUG-20 = DT02-101 (To Do) |
| TC-31 | Sinh thông báo Notification tự động khi mượn sách thành công | YC-15 | DT02-50 | Low | EP | — |
| TC-32 | Trang My Books chỉ hiển thị phiếu mượn của đúng độc giả đang đăng nhập | YC-15 | DT02-50 | High | EP | — |
| TC-62 | Thao tác mượn sách sau khi phiên đăng nhập đã kết thúc bị từ chối | YC-31 | DT02-51 | High | EG | — |
| TC-63 | Chống XSS trên ô tìm kiếm và bình luận đánh giá sách | YC-31 | DT02-51 | High | EG | — |
| TC-64 | Bấm xác nhận mượn liên tiếp (double submit) chỉ tạo đúng 1 phiếu mượn | YC-32 | DT02-52 | High | EG | — |
| TC-83 | Gửi yêu cầu khôi phục mật khẩu với email đã đăng ký | YC-33 | DT02-102 | High | EP | BUG-16 = DT02-109 (To Do) |
| TC-84 | Yêu cầu khôi phục với email không tồn tại không tiết lộ tài khoản | YC-33 | DT02-102 | High | EP | BUG-16 = DT02-109 (To Do) |
| TC-85 | Đặt lại mật khẩu bằng liên kết hợp lệ rồi đăng nhập bằng mật khẩu mới | YC-33 | DT02-102 | High | ST | BUG-16 = DT02-109 (To Do) |
| TC-86 | Liên kết khôi phục mật khẩu dùng lại lần thứ hai bị từ chối | YC-33 | DT02-102 | High | ST | BUG-16 = DT02-109 (To Do) |
| TC-87 | Biên mật khẩu: chuỗi 8 ký tự nhưng thuần số bị từ chối | YC-01 | DT02-41 | Medium | BVA | — |
| TC-88 | Tải lại trang (F5) sau khi mượn, trả, gia hạn không lặp lại thao tác | YC-40 | DT02-103 | High | EG | BUG-18 = DT02-110 (To Do) |
| TC-89 | Phân quyền Django Admin giữa Reader, Librarian và Admin | YC-46 | DT02-104 | High | EP | — |
| TC-129 | [E2E] Độc giả mới: Đăng ký -> Đăng nhập -> Tìm sách -> Mượn -> Nhận thông báo -> Đăng xuất | YC-11 | DT02-46 | High | UC | BUG-20 = DT02-101 (To Do) |
| TC-130 | [E2E] Thủ thư tạo độc giả -> Độc giả mượn tới hạn mức -> Bị chặn -> Trả 1 cuốn -> Mượn lại được | YC-13 | DT02-48 | High | UC | — |

## PHỤ LỤC B — Story Jira liên quan

| YC | Story Jira |
|---|---|
| YC-01 | DT02-41 |
| YC-02 | DT02-42 |
| YC-03 | DT02-43 |
| YC-04 | DT02-44 |
| YC-05 | DT02-45 |
| YC-11 | DT02-46 |
| YC-12 | DT02-47 |
| YC-13 | DT02-48 |
| YC-14 | DT02-49 |
| YC-15 | DT02-50 |
| YC-31 | DT02-51 |
| YC-32 | DT02-52 |
| YC-33 | DT02-102 |
| YC-40 | DT02-103 |
| YC-46 | DT02-104 |

## PHỤ LỤC C — Bug liên quan đến các Story của bạn

| BUG | Jira | Nội dung | Trạng thái |
|---|---|---|---|
| BUG-16 | DT02-109 | Link đặt lại mật khẩu đã dùng vẫn hiện form | To Do |
| BUG-18 | DT02-110 | Đánh dấu đã đọc thông báo chấp nhận GET | To Do |
| BUG-20 | DT02-101 | Độc giả hết hạn thẻ vẫn mượn được sách | To Do |
