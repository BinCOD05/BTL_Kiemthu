# HƯỚNG DẪN CHẠY LƯỢT L5 TRÊN JIRA & AIO TESTS (BẢN UI 136 CA)
**Thành viên:** Lê Xuân Ninh (A45988) — Thành viên Nhóm N05  
**Mã phân công:** `TV3` (tag trong AIO)  
**Phạm vi:** M3. Mượn sách, M4. Trả sách & Tiền phạt, M5. Gia hạn & Đặt trước, M6. Quản trị, phân quyền & phi chức năng  
**Khối lượng của riêng bạn:** 34 Test Cases (TC-43..TC-54, TC-109..TC-128, TC-133..TC-134) | 14 Story liên quan | 2 ca E2E | 5 ca có script Selenium  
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
- **Sách 'Sách Chưa Nhập' (0 bản sao):** Django Admin ➔ **Books › Books** ➔ **Add** ➔ Title `Sách Chưa Nhập`, Total copies `0`, Available copies `0` ➔ **Save**. Không tạo Book copy nào. (Không tạo qua Add Book của thủ thư vì đó là đường dẫn của BUG-11.) *(dùng cho TC-112)*
- **Tài khoản `docgia04`:** đăng xuất ➔ trang Login bấm **Register here** ➔ Username `docgia04`, Email `docgia04@tlu.edu.vn`, Password `DocGia@12345` (2 lần) ➔ Register. Nếu ca yêu cầu docgia04 đang có 1 phiếu Active: đăng nhập docgia04 mượn 1 cuốn còn bản sao (ví dụ 'Refactoring') rồi mới chạy ca. *(dùng cho TC-122)*

---
## BƯỚC 1: Nạp 34 Test Cases của bạn vào AIO Tests (3 phút)
1. Mở link **AIO Tests của DT02** ➔ tab **`Cases`**. Ở cây thư mục bên trái, nếu chưa có thư mục **`UI_v3`** thì bấm **+** tạo thư mục tên `UI_v3` (người đầu tiên làm sẽ tạo, người sau dùng lại).
2. Bấm **`Import cases`** ➔ chọn **`CSV`** ➔ chế độ tạo mới (**Create New Cases**) ➔ chọn file
   **`1_AIO_Cases_4_Le_Xuan_Ninh_A45988_34TC.csv`** trong thư mục này. Thư mục đích: **`UI_v3`**.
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
6. **Kiểm tra nhanh:** trong thư mục `UI_v3` lọc Tag `TV3` phải ra đúng **34 ca**, tiêu đề có tiền tố `[TC-xx]` như bộ cũ, mỗi ca **3 bước**, cột Requirements hiện mã Story `DT02-xx`. Nếu ca nào thiếu Requirements, mở ca ➔ mục **Requirements** ➔ tìm mã Story theo bảng ở Phụ lục A.

> Ca cũ (bản v2 có bước gọi API) trong các thư mục khác **giữ nguyên, không xóa** — đó là lịch sử chạy L1/L2/L3.

---
## BƯỚC 2: Đưa ca của bạn vào Cycle `DT02-CY-6` (1 phút)
1. AIO ➔ tab **`Cycles`** ➔ mở **`DT02-CY-6` – L5 – UI Regression 136 TC (v1.1)** (Cycle này đã được tạo sẵn, đang rỗng).
2. Tab **`Cases`** của Cycle ➔ bấm **`Add cases`** ➔ chọn thư mục `UI_v3` ➔ lọc Tag `TV3` ➔ tick chọn tất cả 34 ca ➔ **Add**.
3. **Gán tên người thực hiện (như lượt cũ):** vẫn ở Cycle, lọc Tag `TV3` ➔ tick chọn cả 34 ca ➔ thao tác hàng loạt **Assign / `Assigned To`** ➔ chọn **Lê Xuân Ninh** (tài khoản Jira của bạn). Khi bạn chạy, AIO tự ghi **Executed By** là bạn.
4. Kiểm tra: số ca trong Cycle tăng thêm đúng 34, cột Assigned To đều là tên bạn. Không thêm ca của người khác.

---
## BƯỚC 3: Chạy từng ca qua giao diện và ghi kết quả (phần chính)
1. Trong Cycle `DT02-CY-6` ➔ tab **`Execution`** ➔ bấm vào ca ➔ màn hình chạy hiện 3 bước.
2. Làm đúng thao tác ở cột **Step** với dữ liệu ở cột **Data**, chỉ dùng chuột/bàn phím trên giao diện web (**không gõ URL tắt, không gọi API**).
3. So với **Expected Result**: đúng ➔ đánh dấu bước **Passed**; sai ➔ **Failed** và ghi vào ô **Actual Result** điều bạn thấy (chép nguyên văn thông báo lỗi).
4. Bước bị Failed: chụp màn hình (`Win+Shift+S`) ➔ dán vào ô **Attachments** của bước. Đặt tên ảnh theo mẫu `L5_TC-xx_buocN.png` nếu lưu ra file.
5. Trạng thái ca: AIO tự gộp từ trạng thái các bước. Nếu không chạy được vì thiếu dữ liệu/ứng dụng lỗi chặn ➔ chọn **Blocked** và ghi lý do.
6. Sau mỗi ca có ghi dữ liệu (mượn, trả, xóa, đăng ký…), **khôi phục CSDL** như ở Bước 0 trước khi sang ca sau, để kết quả không phụ thuộc thứ tự chạy.
7. Ghi song song vào file **`2_Phieu_Ket_Qua_L5_4_Le_Xuan_Ninh_A45988.csv`** (mở bằng Excel): cột *Người thực hiện* đã điền sẵn tên bạn; bạn điền *Ngày chạy*, *Kết quả L5*, *Kết quả thực tế*, *Bug đã liên kết*, *Ảnh bằng chứng*. Trưởng nhóm chép vào sheet kết quả chạy của hồ sơ (cột Người chạy).

> **5 ca có script Selenium** (TC-45, TC-46, TC-47, TC-52, TC-53): vẫn chạy tay theo các bước để lấy kết quả L5. Nếu muốn chạy thêm script làm bằng chứng: `.\.venv\Scripts\pytest tests\selenium_e2e -k "test_library_e2e_pom.py::test_tc15_renew_enforces_max_renews_limit_of_2 or test_library_e2e_pom.py::test_tc14_renew_blocked_when_another_reader_has_pending_reservation or test_library_e2e_pom.py::test_tc16_renew_blocked_for_overdue_loan or test_library_e2e_pom.py::test_tc17_reserve_blocked_when_user_already_borrows_same_book or test_library_e2e_pom.py::test_tc20_reserve_unavailable_book_and_cancel_reservation" -v` (server phải đang chạy). Ghi kết quả script vào cột Ghi chú, không thay cho kết quả chạy tay.

> **Ca E2E** (TC-133, TC-134): mỗi ca đi trọn một luồng nghiệp vụ qua nhiều vai (độc giả ↔ thủ thư). Mở 2 trình duyệt (hoặc 1 cửa sổ thường + 1 cửa sổ ẩn danh) để đăng nhập 2 vai cùng lúc. E2E là **phạm vi kiểm thử từ đầu đến cuối**, chạy tay vẫn là E2E.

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
- Khi xong cả 34 ca: chụp màn hình tab **Execution** của Cycle lọc Tag `TV3` (thấy cột trạng thái) và gửi kèm file `2_Phieu_Ket_Qua_L5_4_Le_Xuan_Ninh_A45988.csv` đã điền vào nhóm.
- Trưởng nhóm tổng hợp 4 phiếu vào hồ sơ `docs\DT02_BoTestCase_UI_ChuanLongChau_136TC.xlsx` và xuất báo cáo Cycle L5.

---
## PHỤ LỤC A — 34 ca của bạn và Bug để liên kết khi Fail

| TC | Tiêu đề | YC | Story Jira | Ưu tiên | Kỹ thuật | Bug có sẵn (trạng thái) |
|---|---|---|---|---|---|---|
| TC-43 | Gia hạn lần 1 hợp lệ cộng thêm đúng 7 ngày vào hạn trả | YC-20 | DT02-62 | High | EP | — |
| TC-44 | Kiểm tra biên số lần gia hạn: Gia hạn lần thứ 2 thành công (đúng biên MAX_RENEWS = 2) | YC-21 | DT02-63 | High | BVA | BUG-02 = DT02-69 (Done) |
| TC-45 | Kiểm tra biên số lần gia hạn: Từ chối gia hạn lần thứ 3 (vượt biên MAX_RENEWS = 2) | YC-21 | DT02-63 | High | BVA | BUG-02 = DT02-69 (Done) |
| TC-46 | Bảng quyết định Gia hạn: Từ chối gia hạn khi sách đang có người khác Đặt trước (Pending) | YC-22 | DT02-64 | High | DT | BUG-01 = DT02-68 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-23 = DT02-90 (To Do) |
| TC-47 | Bảng quyết định Gia hạn: Từ chối gia hạn đối với phiếu mượn đã Quá hạn (Overdue) | YC-23 | DT02-65 | High | DT | BUG-03 = DT02-70 (Done) |
| TC-48 | Bảng quyết định Gia hạn: Từ chối gia hạn khi độc giả đang nợ phạt chưa thanh toán | YC-23 | DT02-65 | High | DT | BUG-03 = DT02-70 (Done) |
| TC-49 | Đặt trước thành công đầu sách đã hết bản sao (available_copies = 0) | YC-24 | DT02-66 | High | EP | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-50 | Chặn đặt trước khi đầu sách vẫn còn bản sao Available | YC-24 | DT02-66 | Medium | EP | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-51 | Chặn đặt trước trùng lặp khi độc giả đã có yêu cầu Pending cho cùng đầu sách | YC-24 | DT02-66 | Medium | EP | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-52 | Chặn độc giả tự Đặt trước chính cuốn sách mà bản thân đang mượn | YC-24 | DT02-66 | Medium | DT | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-53 | Chuyển trạng thái Đặt trước: Độc giả hủy yêu cầu đặt trước đang Pending trên Dashboard | YC-25 | DT02-67 | Medium | ST | — |
| TC-54 | Chặn thao tác gia hạn trên phiếu mượn đã Returned | YC-20 | DT02-62 | Low | ST | — |
| TC-109 | Yêu cầu đặt trước được hoàn tất khi người đặt mượn được sách | YC-24 | DT02-66 | High | ST | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-110 | Người đang mượn có yêu cầu đặt trước của chính mình vẫn gia hạn được | YC-22 | DT02-64 | High | DT | BUG-01 = DT02-68 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-23 = DT02-90 (To Do) |
| TC-111 | Đặt trước khi không còn bản Available nhưng có bản Damaged | YC-24 | DT02-66 | Medium | BVA | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-112 | Đặt trước đầu sách không có bản sao vật lý nào | YC-24 | DT02-66 | Low | BVA | BUG-04 = DT02-71 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-22 = DT02-89 (To Do) |
| TC-113 | Hủy một yêu cầu đặt trước đã bị hủy trước đó | YC-25 | DT02-67 | Medium | ST | — |
| TC-114 | Độc giả chỉ thấy và chỉ hủy được yêu cầu đặt trước của chính mình | YC-25 | DT02-67 | High | EP | — |
| TC-115 | Hàng đợi đặt trước nhiều người: người thứ hai vẫn chờ sau khi người đầu được giữ sách | YC-25 | DT02-67 | High | DT | — |
| TC-116 | Đặt trước, hủy rồi đặt trước lại cùng đầu sách | YC-25 | DT02-67 | Medium | ST | — |
| TC-117 | Yêu cầu đặt trước đã quá hạn giữ chỗ không chặn gia hạn | YC-41 | DT02-85 | High | DT | BUG-23 = DT02-90 (To Do) |
| TC-118 | Nhận thông báo 'Book Reserved' sau khi đặt trước thành công | YC-34 | DT02-81 | Medium | EP | — |
| TC-119 | Quản lý Thể loại: thêm, sửa rồi xóa trọn vòng đời | YC-38 | DT02-105 | Medium | ST | — |
| TC-120 | Phiếu quá ngày hẹn trả được hiển thị quá hạn và tính vào thống kê | YC-42 | DT02-86 | Medium | EP | BUG-24 = DT02-91 (To Do) |
| TC-121 | Quản lý Nhà xuất bản: thêm, sửa rồi xóa trọn vòng đời | YC-38 | DT02-105 | Medium | ST | — |
| TC-122 | Trả sách khi có nhiều người đặt trước: chỉ người đầu hàng đợi được báo | YC-16 | DT02-72 | High | DT | BUG-05 = DT02-79 (To Do) |
| TC-123 | Thêm và sửa Tác giả | YC-38 | DT02-105 | Medium | EP | — |
| TC-124 | Gia hạn được lại ngay sau khi thanh toán hết tiền phạt | YC-23 | DT02-65 | High | ST | BUG-03 = DT02-70 (Done) |
| TC-125 | Gia hạn được phép trở lại sau khi người đặt trước hủy yêu cầu | YC-22 | DT02-64 | Medium | ST | BUG-01 = DT02-68 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-23 = DT02-90 (To Do) |
| TC-126 | Hai độc giả cùng xác nhận mượn bản sao cuối cùng gần như đồng thời | YC-32 | DT02-52 | High | EG | — |
| TC-127 | Thao tác trả sách sau khi phiên đăng nhập đã kết thúc bị từ chối | YC-31 | DT02-51 | High | EG | — |
| TC-128 | Thời gian tải trang My Books và Fine History dưới 1.5 giây | YC-29 | DT02-59 | Medium | EP | — |
| TC-133 | [E2E] Hàng đợi đặt trước: Gia hạn bị chặn -> Trả sách -> Người đặt trước được báo và mượn | YC-22 | DT02-64 | High | UC | BUG-01 = DT02-68 (Done)<br>BUG-21 = DT02-88 (To Do)<br>BUG-23 = DT02-90 (To Do) |
| TC-134 | [E2E] Vòng đời gia hạn: Mượn -> Gia hạn 2 lần -> Lần 3 bị chặn -> Trả đúng hạn không phạt | YC-21 | DT02-63 | High | UC | BUG-02 = DT02-69 (Done) |

## PHỤ LỤC B — Story Jira liên quan

| YC | Story Jira |
|---|---|
| YC-16 | DT02-72 |
| YC-20 | DT02-62 |
| YC-21 | DT02-63 |
| YC-22 | DT02-64 |
| YC-23 | DT02-65 |
| YC-24 | DT02-66 |
| YC-25 | DT02-67 |
| YC-29 | DT02-59 |
| YC-31 | DT02-51 |
| YC-32 | DT02-52 |
| YC-34 | DT02-81 |
| YC-38 | DT02-105 |
| YC-41 | DT02-85 |
| YC-42 | DT02-86 |

## PHỤ LỤC C — Bug liên quan đến các Story của bạn

| BUG | Jira | Nội dung | Trạng thái |
|---|---|---|---|
| BUG-01 | DT02-68 | Gia hạn được sách đang có người khác đặt trước | Done |
| BUG-02 | DT02-69 | Không chặn gia hạn quá MAX_RENEWS = 2 | Done |
| BUG-03 | DT02-70 | Phiếu quá hạn vẫn gia hạn được, bỏ qua tiền phạt | Done |
| BUG-04 | DT02-71 | Người đang mượn tự đặt trước được chính cuốn sách đó | Done |
| BUG-05 | DT02-79 | Trả sách có người đặt trước: bản sao về Available thay vì giữ chỗ | To Do |
| BUG-21 | DT02-88 | Đặt trước của chính độc giả chặn chính họ gia hạn | To Do |
| BUG-22 | DT02-89 | Đặt trước được sách không còn bản sao nào | To Do |
| BUG-23 | DT02-90 | Đặt trước đã hết hiệu lực vẫn chặn gia hạn | To Do |
| BUG-24 | DT02-91 | Không có chỗ nào gán trạng thái Overdue cho phiếu quá hạn | To Do |
