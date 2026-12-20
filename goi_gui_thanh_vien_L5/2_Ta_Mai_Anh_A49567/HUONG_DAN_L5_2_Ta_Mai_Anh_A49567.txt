# HƯỚNG DẪN CHẠY LƯỢT L5 TRÊN JIRA & AIO TESTS (BẢN UI 136 CA)
**Thành viên:** Tạ Mai Anh (A49567) — Thành viên Nhóm N05  
**Mã phân công:** `TV4` (tag trong AIO)  
**Phạm vi:** M1. Tài khoản & Đăng nhập, M2. Danh mục & Tìm kiếm sách, M6. Quản trị, phân quyền & phi chức năng  
**Khối lượng của riêng bạn:** 34 Test Cases (TC-11..TC-20, TC-58..TC-61, TC-65..TC-82, TC-135..TC-136) | 13 Story liên quan | 2 ca E2E | 4 ca có script Selenium  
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
- **Thể loại 'Triết học' (chưa có sách):** đăng nhập Django Admin bằng `admin / Admin@12345` ➔ **Books › Categories** ➔ **Add** ➔ Category name: `Triết học` ➔ **Save**. Không gắn sách nào vào thể loại này. *(dùng cho TC-70)*
- **Sách 'Sách Tạm':** đăng nhập `thuthu / ThuThu@12345` ➔ **Manage Books** ➔ **Add Book** ➔ Title `Sách Tạm`, ISBN `9780000000001`, số bản sao `1`, các ô khác chọn giá trị bất kỳ ➔ lưu. Tạo lại mỗi lần chạy vì ca kiểm thử sẽ xóa nó. *(dùng cho TC-71)*

---
## BƯỚC 1: Nạp 34 Test Cases của bạn vào AIO Tests (3 phút)
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`**. Ở cây thư mục bên trái, nếu chưa có thư mục **`UI_v3`** thì bấm **+** tạo thư mục tên `UI_v3` (người đầu tiên làm sẽ tạo, người sau dùng lại).
2. Bấm **`Import cases`** ➔ chọn **`CSV`** ➔ chế độ tạo mới (**Create New Cases**) ➔ chọn file
   **`1_AIO_Cases_2_Ta_Mai_Anh_A49567_34TC.csv`** trong thư mục này. Thư mục đích: **`UI_v3`**.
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
6. **Kiểm tra nhanh:** trong thư mục `UI_v3` lọc Tag `TV4` phải ra đúng **34 ca**, tiêu đề có tiền tố `[TC-xx]` như bộ cũ, mỗi ca **3 bước**, cột Requirements hiện mã Story `DT02-xx`. Nếu ca nào thiếu Requirements, mở ca ➔ mục **Requirements** ➔ tìm mã Story theo bảng ở Phụ lục A.

> Ca cũ (bản v2 có bước gọi API) trong các thư mục khác **giữ nguyên, không xóa** — đó là lịch sử chạy L1/L2/L3.

---
## BƯỚC 2: Đưa ca của bạn vào Cycle `DT02-CY-6` (1 phút)
1. AIO ➔ tab **`Cycles`** ➔ mở **`DT02-CY-6` – L5 – UI Regression 136 TC (v1.1)** (Cycle này đã được tạo sẵn, đang rỗng).
2. Tab **`Cases`** của Cycle ➔ bấm **`Add cases`** ➔ chọn thư mục `UI_v3` ➔ lọc Tag `TV4` ➔ tick chọn tất cả 34 ca ➔ **Add**.
3. **Gán tên người thực hiện (như lượt cũ):** vẫn ở Cycle, lọc Tag `TV4` ➔ tick chọn cả 34 ca ➔ thao tác hàng loạt **Assign / `Assigned To`** ➔ chọn **Tạ Mai Anh** (tài khoản Jira của bạn). Khi bạn chạy, AIO tự ghi **Executed By** là bạn.
4. Kiểm tra: số ca trong Cycle tăng thêm đúng 34, cột Assigned To đều là tên bạn. Không thêm ca của người khác.

---
## BƯỚC 3: Chạy từng ca qua giao diện và ghi kết quả (phần chính)
1. Trong Cycle `DT02-CY-6` ➔ tab **`Execution`** ➔ bấm vào ca ➔ màn hình chạy hiện 3 bước.
2. Làm đúng thao tác ở cột **Step** với dữ liệu ở cột **Data**, chỉ dùng chuột/bàn phím trên giao diện web (**không gõ URL tắt, không gọi API**).
3. So với **Expected Result**: đúng ➔ đánh dấu bước **Passed**; sai ➔ **Failed** và ghi vào ô **Actual Result** điều bạn thấy (chép nguyên văn thông báo lỗi).
4. Bước bị Failed: chụp màn hình (`Win+Shift+S`) ➔ dán vào ô **Attachments** của bước. Đặt tên ảnh theo mẫu `L5_TC-xx_buocN.png` nếu lưu ra file.
5. Trạng thái ca: AIO tự gộp từ trạng thái các bước. Nếu không chạy được vì thiếu dữ liệu/ứng dụng lỗi chặn ➔ chọn **Blocked** và ghi lý do.
6. Sau mỗi ca có ghi dữ liệu (mượn, trả, xóa, đăng ký…), **khôi phục CSDL** như ở Bước 0 trước khi sang ca sau, để kết quả không phụ thuộc thứ tự chạy.
7. Ghi song song vào file **`2_Phieu_Ket_Qua_L5_2_Ta_Mai_Anh_A49567.csv`** (mở bằng Excel): cột *Người thực hiện* đã điền sẵn tên bạn; bạn điền *Ngày chạy*, *Kết quả L5*, *Kết quả thực tế*, *Bug đã liên kết*, *Ảnh bằng chứng*. Trưởng nhóm chép vào sheet kết quả chạy của hồ sơ (cột Người chạy).

> **4 ca có script Selenium** (TC-12, TC-13, TC-58, TC-74): vẫn chạy tay theo các bước để lấy kết quả L5. Nếu muốn chạy thêm script làm bằng chứng: `.\.venv\Scripts\pytest tests\selenium_e2e -k "test_library_e2e_pom.py::test_tc07_catalog_pagination_renders_clean_html_without_raw_tags or test_library_e2e_pom.py::test_tc06_catalog_search_by_keyword_and_empty_result or test_library_e2e_pom.py::test_tc18_staff_dashboard_counts_overdue_status_loans or test_library_e2e_pom.py::test_tc01_homepage_and_guest_redirect" -v` (server phải đang chạy). Ghi kết quả script vào cột Ghi chú, không thay cho kết quả chạy tay.

> **Ca E2E** (TC-135, TC-136): mỗi ca đi trọn một luồng nghiệp vụ qua nhiều vai (độc giả ↔ thủ thư). Mở 2 trình duyệt (hoặc 1 cửa sổ thường + 1 cửa sổ ẩn danh) để đăng nhập 2 vai cùng lúc. E2E là **phạm vi kiểm thử từ đầu đến cuối**, chạy tay vẫn là E2E.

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
- Khi xong cả 34 ca: chụp màn hình tab **Execution** của Cycle lọc Tag `TV4` (thấy cột trạng thái) và gửi kèm file `2_Phieu_Ket_Qua_L5_2_Ta_Mai_Anh_A49567.csv` đã điền vào nhóm.
- Trưởng nhóm tổng hợp 4 phiếu vào hồ sơ `docs\DT02_BoTestCase_UI_ChuanLongChau_136TC.xlsx` và xuất báo cáo Cycle L5.

---
## PHỤ LỤC A — 34 ca của bạn và Bug để liên kết khi Fail

| TC | Tiêu đề | YC | Story Jira | Ưu tiên | Kỹ thuật | Bug có sẵn (trạng thái) |
|---|---|---|---|---|---|---|
| TC-11 | Hiển thị danh mục sách trang 1 tối đa 8 cuốn và trạng thái bản sao | YC-06 | DT02-53 | High | EP | BUG-08 = DT02-78 (Done) |
| TC-12 | Kiểm tra hiển thị thanh phân trang không chứa mã template lỗi | YC-06 | DT02-53 | High | EP | BUG-08 = DT02-78 (Done) |
| TC-13 | Tìm kiếm sách theo từ khóa tiêu đề khớp một phần không phân biệt hoa thường | YC-07 | DT02-54 | High | EP | — |
| TC-14 | Tìm kiếm sách theo mã ISBN chính xác | YC-07 | DT02-54 | Medium | EP | — |
| TC-15 | Tìm kiếm với từ khóa không tồn tại hiển thị thông báo rỗng | YC-07 | DT02-54 | Medium | EP | — |
| TC-16 | Lọc danh mục sách theo Thể loại kết hợp sắp xếp Z-A | YC-08 | DT02-55 | Medium | EP | — |
| TC-17 | Trang chi tiết sách hiển thị nút Borrow khi còn bản sao và nút Reserve khi hết bản sao | YC-09 | DT02-56 | High | EP | — |
| TC-18 | Kiểm tra biên đánh giá sách hợp lệ ở mốc 1 sao và 5 sao | YC-10 | DT02-57 | Medium | BVA | — |
| TC-19 | Kiểm tra biên ngoài: ô chọn sao không cho phép 0 sao và 6 sao | YC-10 | DT02-57 | Medium | BVA | — |
| TC-20 | Cập nhật và xóa đánh giá sách tính lại đúng điểm trung bình | YC-10 | DT02-57 | Low | ST | — |
| TC-58 | Staff Dashboard đếm chính xác tổng số sách quá hạn (Overdue Books) | YC-28 | DT02-58 | High | DT | BUG-06 = DT02-61 (Done) |
| TC-59 | Thủ thư xuất 3 tệp báo cáo thống kê Excel (.xlsx) từ trang Reports | YC-39 | DT02-84 | Medium | EP | — |
| TC-60 | Thời gian tải trang Browse Books và Staff Dashboard dưới 1.5 giây | YC-29 | DT02-59 | Medium | EP | — |
| TC-61 | Ô tìm kiếm trực tiếp trả kết quả dưới 0.5 giây | YC-30 | DT02-60 | Medium | EP | — |
| TC-65 | Tìm kiếm sách theo tên tác giả | YC-07 | DT02-54 | Medium | EP | — |
| TC-66 | Biên từ khóa rỗng: xóa trắng ô tìm kiếm trả về toàn bộ danh mục | YC-07 | DT02-54 | Medium | BVA | — |
| TC-67 | Tìm kiếm với ký tự đặc biệt và chuỗi tấn công SQL không gây lỗi | YC-07 | DT02-54 | High | EG | — |
| TC-68 | Biên phân trang: trang đầu và trang cuối | YC-06 | DT02-53 | Medium | BVA | BUG-08 = DT02-78 (Done) |
| TC-69 | Xóa từ khóa tìm kiếm khôi phục danh mục và thanh phân trang | YC-06 | DT02-53 | Medium | ST | BUG-08 = DT02-78 (Done) |
| TC-70 | Lọc theo thể loại chưa có đầu sách nào | YC-08 | DT02-55 | Low | EP | — |
| TC-71 | Mở trang chi tiết của đầu sách vừa bị xóa | YC-09 | DT02-56 | Medium | EP | — |
| TC-72 | Mỗi độc giả tối đa một đánh giá cho một đầu sách | YC-10 | DT02-57 | Medium | DT | — |
| TC-73 | Độc giả không xóa được đánh giá của độc giả khác | YC-10 | DT02-57 | High | EP | — |
| TC-74 | Khách chưa đăng nhập không có lối vào form đánh giá | YC-10 | DT02-57 | Medium | EP | — |
| TC-75 | Xem danh sách thông báo và bộ đếm chưa đọc | YC-34 | DT02-81 | Medium | EP | — |
| TC-76 | Chuyển trạng thái: đánh dấu một thông báo đã đọc | YC-34 | DT02-81 | Medium | ST | — |
| TC-77 | Đánh dấu tất cả thông báo là đã đọc | YC-34 | DT02-81 | Low | EP | — |
| TC-78 | Thông báo của độc giả này không hiển thị và không bị tác động bởi độc giả khác | YC-34 | DT02-81 | Medium | EP | — |
| TC-79 | Thủ thư tải lên rồi xóa tài nguyên số của một đầu sách | YC-35 | DT02-82 | Medium | ST | — |
| TC-80 | Độc giả không có chức năng tải lên hay xóa tài nguyên số | YC-35 | DT02-82 | High | EP | — |
| TC-81 | Tải xuống tài nguyên số tăng bộ đếm lượt tải đúng 1 | YC-36 | DT02-83 | Medium | EP | — |
| TC-82 | Tải xuống tài nguyên số không có tệp đính kèm | YC-36 | DT02-83 | Medium | EP | — |
| TC-135 | [E2E] Duyệt danh mục -> Lọc + sắp xếp -> Xem chi tiết -> Mượn -> Đánh giá -> Điểm trung bình cập nhật | YC-10 | DT02-57 | High | UC | — |
| TC-136 | [E2E] Quên mật khẩu -> Đặt lại -> Đăng nhập -> Cập nhật hồ sơ -> Tải thẻ thư viện | YC-33 | DT02-102 | High | UC | BUG-16 = DT02-109 (To Do) |

## PHỤ LỤC B — Story Jira liên quan

| YC | Story Jira |
|---|---|
| YC-06 | DT02-53 |
| YC-07 | DT02-54 |
| YC-08 | DT02-55 |
| YC-09 | DT02-56 |
| YC-10 | DT02-57 |
| YC-28 | DT02-58 |
| YC-29 | DT02-59 |
| YC-30 | DT02-60 |
| YC-33 | DT02-102 |
| YC-34 | DT02-81 |
| YC-35 | DT02-82 |
| YC-36 | DT02-83 |
| YC-39 | DT02-84 |

## PHỤ LỤC C — Bug liên quan đến các Story của bạn

| BUG | Jira | Nội dung | Trạng thái |
|---|---|---|---|
| BUG-06 | DT02-61 | Thẻ 'Overdue Books' trên Dashboard đếm sai | Done |
| BUG-08 | DT02-78 | Vỡ thẻ phân trang /books/ và sai đường dẫn main.js | Done |
| BUG-16 | DT02-109 | Link đặt lại mật khẩu đã dùng vẫn hiện form | To Do |
