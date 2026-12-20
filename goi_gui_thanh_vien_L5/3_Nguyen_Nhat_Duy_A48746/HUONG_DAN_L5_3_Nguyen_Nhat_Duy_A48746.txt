# HƯỚNG DẪN CHẠY LƯỢT L5 TRÊN JIRA & AIO TESTS (BẢN UI 136 CA)
**Thành viên:** Nguyễn Nhất Duy (A48746) — Thành viên Nhóm N05  
**Mã phân công:** `TV2` (tag trong AIO)  
**Phạm vi:** M3. Mượn sách, M4. Trả sách & Tiền phạt, M6. Quản trị, phân quyền & phi chức năng  
**Khối lượng của riêng bạn:** 34 Test Cases (TC-33..TC-42, TC-55..TC-57, TC-90..TC-108, TC-131..TC-132) | 12 Story liên quan | 2 ca E2E | 4 ca có script Selenium  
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

### Dữ liệu riêng cần tạo thêm cho ca của bạn (làm sau khi khôi phục, trước ca tương ứng)
- **Tài khoản `docgia04`:** đăng xuất ➔ trang Login bấm **Register here** ➔ Username `docgia04`, Email `docgia04@tlu.edu.vn`, Password `DocGia@12345` (2 lần) ➔ Register. Nếu ca yêu cầu docgia04 đang có 1 phiếu Active: đăng nhập docgia04 mượn 1 cuốn còn bản sao (ví dụ 'Refactoring') rồi mới chạy ca. *(dùng cho TC-106)*
- **Tài khoản `docgia05` hết hạn thẻ:** tạo `docgia05` giống docgia04 (Email `docgia05@tlu.edu.vn`) ➔ Django Admin ➔ **Users › Custom users** ➔ mở `docgia05` ➔ mục **Role & Membership** đặt **Membership expiry** = hôm nay trừ 30 ngày ➔ **Save**. *(dùng cho TC-107)*

---
## BƯỚC 1: Nạp 34 Test Cases của bạn vào AIO Tests (3 phút)
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`**. Ở cây thư mục bên trái, nếu chưa có thư mục **`UI_v3`** thì bấm **+** tạo thư mục tên `UI_v3` (người đầu tiên làm sẽ tạo, người sau dùng lại).
2. Bấm **`Import cases`** ➔ chọn **`CSV`** ➔ chế độ tạo mới (**Create New Cases**) ➔ chọn file
   **`1_AIO_Cases_3_Nguyen_Nhat_Duy_A48746_34TC.csv`** trong thư mục này. Thư mục đích: **`UI_v3`**.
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
6. **Kiểm tra nhanh:** trong thư mục `UI_v3` lọc Tag `TV2` phải ra đúng **34 ca**, tiêu đề có tiền tố `[TC-xx]` như bộ cũ, mỗi ca **3 bước**, cột Requirements hiện mã Story `DT02-xx`. Nếu ca nào thiếu Requirements, mở ca ➔ mục **Requirements** ➔ tìm mã Story theo bảng ở Phụ lục A.

> Ca cũ (bản v2 có bước gọi API) trong các thư mục khác **giữ nguyên, không xóa** — đó là lịch sử chạy L1/L2/L3.

---
## BƯỚC 2: Đưa ca của bạn vào Cycle `DT02-CY-6` (1 phút)
1. AIO ➔ tab **`Cycles`** ➔ mở **`DT02-CY-6` – L5 – UI Regression 136 TC (v1.1)** (Cycle này đã được tạo sẵn, đang rỗng).
2. Tab **`Cases`** của Cycle ➔ bấm **`Add cases`** ➔ chọn thư mục `UI_v3` ➔ lọc Tag `TV2` ➔ tick chọn tất cả 34 ca ➔ **Add**.
3. **Gán tên người thực hiện (như lượt cũ):** vẫn ở Cycle, lọc Tag `TV2` ➔ tick chọn cả 34 ca ➔ thao tác hàng loạt **Assign / `Assigned To`** ➔ chọn **Nguyễn Nhất Duy** (tài khoản Jira của bạn). Khi bạn chạy, AIO tự ghi **Executed By** là bạn.
4. Kiểm tra: số ca trong Cycle tăng thêm đúng 34, cột Assigned To đều là tên bạn. Không thêm ca của người khác.

---
## BƯỚC 3: Chạy từng ca qua giao diện và ghi kết quả (phần chính)
1. Trong Cycle `DT02-CY-6` ➔ tab **`Execution`** ➔ bấm vào ca ➔ màn hình chạy hiện 3 bước.
2. Làm đúng thao tác ở cột **Step** với dữ liệu ở cột **Data**, chỉ dùng chuột/bàn phím trên giao diện web (**không gõ URL tắt, không gọi API**).
3. So với **Expected Result**: đúng ➔ đánh dấu bước **Passed**; sai ➔ **Failed** và ghi vào ô **Actual Result** điều bạn thấy (chép nguyên văn thông báo lỗi).
4. Bước bị Failed: chụp màn hình (`Win+Shift+S`) ➔ dán vào ô **Attachments** của bước. Đặt tên ảnh theo mẫu `L5_TC-xx_buocN.png` nếu lưu ra file.
5. Trạng thái ca: AIO tự gộp từ trạng thái các bước. Nếu không chạy được vì thiếu dữ liệu/ứng dụng lỗi chặn ➔ chọn **Blocked** và ghi lý do.
6. Sau mỗi ca có ghi dữ liệu (mượn, trả, xóa, đăng ký…), **khôi phục CSDL** như ở Bước 0 trước khi sang ca sau, để kết quả không phụ thuộc thứ tự chạy.
7. Ghi song song vào file **`2_Phieu_Ket_Qua_L5_3_Nguyen_Nhat_Duy_A48746.csv`** (mở bằng Excel): cột *Người thực hiện* đã điền sẵn tên bạn; bạn điền *Ngày chạy*, *Kết quả L5*, *Kết quả thực tế*, *Bug đã liên kết*, *Ảnh bằng chứng*. Trưởng nhóm chép vào sheet kết quả chạy của hồ sơ (cột Người chạy).

> **4 ca có script Selenium** (TC-33, TC-36, TC-40, TC-57): vẫn chạy tay theo các bước để lấy kết quả L5. Nếu muốn chạy thêm script làm bằng chứng: `.\.venv\Scripts\pytest tests\selenium_e2e -k "test_library_e2e_pom.py::test_tc11_return_on_time_book_no_fine or test_library_e2e_pom.py::test_tc12_return_overdue_book_calculates_exact_fine or test_library_e2e_pom.py::test_tc13_pay_unpaid_fine_clears_reader_debt or test_library_e2e_pom.py::test_tc19_staff_edit_reader_rejects_non_positive_borrowing_limit" -v` (server phải đang chạy). Ghi kết quả script vào cột Ghi chú, không thay cho kết quả chạy tay.

> **Ca E2E** (TC-131, TC-132): mỗi ca đi trọn một luồng nghiệp vụ qua nhiều vai (độc giả ↔ thủ thư). Mở 2 trình duyệt (hoặc 1 cửa sổ thường + 1 cửa sổ ẩn danh) để đăng nhập 2 vai cùng lúc. E2E là **phạm vi kiểm thử từ đầu đến cuối**, chạy tay vẫn là E2E.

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
- Khi xong cả 34 ca: chụp màn hình tab **Execution** của Cycle lọc Tag `TV2` (thấy cột trạng thái) và gửi kèm file `2_Phieu_Ket_Qua_L5_3_Nguyen_Nhat_Duy_A48746.csv` đã điền vào nhóm.
- Trưởng nhóm tổng hợp 4 phiếu vào hồ sơ `docs\DT02_BoTestCase_UI_ChuanLongChau_136TC.xlsx` và xuất báo cáo Cycle L5.

---
## PHỤ LỤC A — 34 ca của bạn và Bug để liên kết khi Fail

| TC | Tiêu đề | YC | Story Jira | Ưu tiên | Kỹ thuật | Bug có sẵn (trạng thái) |
|---|---|---|---|---|---|---|
| TC-33 | Kiểm tra biên ngày trả: Trả sách sớm trước hạn 5 ngày (phạt = 0) | YC-16 | DT02-72 | High | BVA | BUG-05 = DT02-79 (To Do) |
| TC-34 | Kiểm tra biên ngày trả: Trả sách đúng vào ngày hết hạn (0 ngày quá hạn -> phạt = 0) | YC-16 | DT02-72 | High | BVA | BUG-05 = DT02-79 (To Do) |
| TC-35 | Kiểm tra biên ngày trả: Trả sách trễ đúng 1 ngày sau hạn (phạt = 5.00) | YC-17 | DT02-73 | High | BVA | BUG-24 = DT02-91 (To Do) |
| TC-36 | Trả sách quá hạn 4 ngày tính đúng tiền phạt 20.00 trên giao diện Web | YC-17 | DT02-73 | High | EP | BUG-24 = DT02-91 (To Do) |
| TC-37 | Chặn thao tác trả lại một phiếu mượn đã Returned trước đó | YC-18 | DT02-74 | Medium | ST | — |
| TC-38 | Trả sách đang có độc giả khác Đặt trước (Pending) phải giữ bản sao cho hàng đợi | YC-16 | DT02-72 | High | DT | BUG-05 = DT02-79 (To Do) |
| TC-39 | Hiển thị danh sách khoản phạt chưa đóng và đã đóng tại trang Fine History | YC-19 | DT02-75 | Medium | EP | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-40 | Thanh toán khoản phạt thành công cập nhật trạng thái Paid và xóa dư nợ độc giả | YC-19 | DT02-75 | High | ST | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-41 | Độc giả chỉ thấy và chỉ thanh toán được khoản phạt của chính mình | YC-19 | DT02-75 | Medium | EP | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-42 | Gửi thông báo nhắc phạt Fine Applied khi trả sách quá hạn | YC-17 | DT02-73 | Low | EP | BUG-24 = DT02-91 (To Do) |
| TC-55 | Thủ thư thêm đầu sách mới tự động sinh đúng số lượng bản sao | YC-26 | DT02-76 | Medium | EP | BUG-09 = DT02-92 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-14 = DT02-97 (To Do)<br>BUG-17 = DT02-99 (To Do) |
| TC-56 | Kiểm tra biên cập nhật hạn mức mượn Độc giả hợp lệ (borrowing_limit = 1) | YC-27 | DT02-77 | Medium | BVA | BUG-07 = DT02-80 (Done) |
| TC-57 | Kiểm tra biên không hợp lệ khi Thủ thư nhập hạn mức mượn <= 0 (0 hoặc số âm -5) | YC-27 | DT02-77 | High | BVA | BUG-07 = DT02-80 (Done) |
| TC-90 | Biên trên của tiền phạt: quá hạn 30 ngày tính đúng 150.00 | YC-17 | DT02-73 | Medium | BVA | BUG-24 = DT02-91 (To Do) |
| TC-91 | Thanh toán một phần khoản phạt | YC-19 | DT02-75 | Medium | DT | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-92 | Thanh toán lại một khoản phạt đã Paid không trừ tiền hai lần | YC-19 | DT02-75 | High | EG | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-93 | Biên dưới của dư nợ: Total Fines không bao giờ nhỏ hơn 0 | YC-19 | DT02-75 | Medium | BVA | BUG-13 = DT02-96 (To Do)<br>BUG-19 = DT02-100 (To Do) |
| TC-94 | Trả sách tính lại số bản sao sẵn có theo số bản Available thực tế | YC-16 | DT02-72 | High | EP | BUG-05 = DT02-79 (To Do) |
| TC-95 | Nút Return và Renew chỉ hiển thị trên phiếu đang mượn | YC-18 | DT02-74 | High | EP | — |
| TC-96 | Thêm đầu sách với mã ISBN đã tồn tại | YC-45 | DT02-108 | High | EP | BUG-09 = DT02-92 (To Do)<br>BUG-10 = DT02-93 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-12 = DT02-95 (To Do) |
| TC-97 | Thêm đầu sách với số bản sao không phải số | YC-45 | DT02-108 | High | EP | BUG-09 = DT02-92 (To Do)<br>BUG-10 = DT02-93 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-12 = DT02-95 (To Do) |
| TC-98 | Biên số bản sao: giá trị 0 và số âm khi thêm đầu sách | YC-45 | DT02-108 | Medium | BVA | BUG-09 = DT02-92 (To Do)<br>BUG-10 = DT02-93 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-12 = DT02-95 (To Do) |
| TC-99 | Thêm đầu sách thiếu trường tiêu đề bắt buộc | YC-45 | DT02-108 | Medium | EP | BUG-09 = DT02-92 (To Do)<br>BUG-10 = DT02-93 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-12 = DT02-95 (To Do) |
| TC-100 | Sửa đầu sách tăng số bản sao sinh thêm bản sao vật lý | YC-26 | DT02-76 | Medium | EP | BUG-09 = DT02-92 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-14 = DT02-97 (To Do)<br>BUG-17 = DT02-99 (To Do) |
| TC-101 | Xóa đầu sách đang có phiếu mượn Active không làm mất lịch sử | YC-43 | DT02-106 | High | DT | BUG-14 = DT02-97 (To Do)<br>BUG-15 = DT02-98 (To Do) |
| TC-102 | Xóa tác giả không xóa theo đầu sách của tác giả đó | YC-38 | DT02-105 | Medium | EP | — |
| TC-103 | Thủ thư tạo hồ sơ độc giả mới | YC-37 | DT02-87 | Medium | EP | BUG-15 = DT02-98 (To Do) |
| TC-104 | Tạo hồ sơ độc giả với email đã tồn tại | YC-37 | DT02-87 | Medium | EP | BUG-15 = DT02-98 (To Do) |
| TC-105 | Xóa hồ sơ độc giả đang có phiếu mượn chưa trả | YC-43 | DT02-106 | High | DT | BUG-14 = DT02-97 (To Do)<br>BUG-15 = DT02-98 (To Do) |
| TC-106 | Khóa tài khoản độc giả (bỏ chọn Active) chặn đăng nhập | YC-27 | DT02-77 | Medium | ST | BUG-07 = DT02-80 (Done) |
| TC-107 | Mượn sách bằng tài khoản có thẻ thành viên đã hết hạn | YC-44 | DT02-107 | High | DT | BUG-20 = DT02-101 (To Do) |
| TC-108 | Reader Dashboard đếm đúng số sách quá hạn của chính độc giả | YC-28 | DT02-58 | High | DT | BUG-06 = DT02-61 (Done) |
| TC-131 | [E2E] Trả sách quá hạn -> Bị phạt -> Bị chặn mượn -> Nộp phạt -> Mượn lại được | YC-17 | DT02-73 | High | UC | BUG-24 = DT02-91 (To Do) |
| TC-132 | [E2E] Thủ thư thêm sách -> Độc giả tìm và mượn -> Thủ thư xem Dashboard và xuất báo cáo | YC-26 | DT02-76 | High | UC | BUG-09 = DT02-92 (To Do)<br>BUG-11 = DT02-94 (To Do)<br>BUG-14 = DT02-97 (To Do)<br>BUG-17 = DT02-99 (To Do) |

## PHỤ LỤC B — Story Jira liên quan

| YC | Story Jira |
|---|---|
| YC-16 | DT02-72 |
| YC-17 | DT02-73 |
| YC-18 | DT02-74 |
| YC-19 | DT02-75 |
| YC-26 | DT02-76 |
| YC-27 | DT02-77 |
| YC-28 | DT02-58 |
| YC-37 | DT02-87 |
| YC-38 | DT02-105 |
| YC-43 | DT02-106 |
| YC-44 | DT02-107 |
| YC-45 | DT02-108 |

## PHỤ LỤC C — Bug liên quan đến các Story của bạn

| BUG | Jira | Nội dung | Trạng thái |
|---|---|---|---|
| BUG-05 | DT02-79 | Trả sách có người đặt trước: bản sao về Available thay vì giữ chỗ | To Do |
| BUG-06 | DT02-61 | Thẻ 'Overdue Books' trên Dashboard đếm sai | Done |
| BUG-07 | DT02-80 | Edit Reader cho lưu hạn mức mượn âm/0 | Done |
| BUG-09 | DT02-92 | Thêm sách trùng ISBN làm sập trang (500) | To Do |
| BUG-10 | DT02-93 | Số bản sao không phải số làm sập trang (500) | To Do |
| BUG-11 | DT02-94 | Tạo được sách với số bản sao 0 hoặc âm | To Do |
| BUG-12 | DT02-95 | Tạo được sách có tiêu đề rỗng | To Do |
| BUG-13 | DT02-96 | Thanh toán lại khoản phạt đã Paid vẫn trừ tiền | To Do |
| BUG-14 | DT02-97 | Xóa sách xóa luôn lịch sử phiếu mượn | To Do |
| BUG-15 | DT02-98 | Xóa độc giả đang giữ sách làm mất phiếu mượn | To Do |
| BUG-17 | DT02-99 | Form sửa sách bỏ qua số bản sao nhập vào | To Do |
| BUG-19 | DT02-100 | Không thanh toán một phần được | To Do |
| BUG-20 | DT02-101 | Độc giả hết hạn thẻ vẫn mượn được sách | To Do |
| BUG-24 | DT02-91 | Không có chỗ nào gán trạng thái Overdue cho phiếu quá hạn | To Do |
