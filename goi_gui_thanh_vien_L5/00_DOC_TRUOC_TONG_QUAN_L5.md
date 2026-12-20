# GÓI GỬI THÀNH VIÊN — LƯỢT L5 (BỘ 136 CA CHỈ QUA GIAO DIỆN)

## Trạng thái Jira/AIO đã chuẩn bị sẵn (20/12/2026)
- Jira DT02: **46 Story + 24 Bug**, mã thật `DT02-41..DT02-110`; mọi Bug đã liên kết *relates to* Story; nhãn đã chuẩn hóa.
- Mới tạo: Story YC-38 = DT02-105, YC-43 = DT02-106, YC-44 = DT02-107, YC-45 = DT02-108; Bug BUG-16 = DT02-109, BUG-18 = DT02-110.
- Trạng thái Bug: Done = BUG-01, 02, 03, 04, 06, 07, 08 (đã sửa ở v1.1). Còn lại 17 Bug ở **To Do** (BUG-05, 09..24) vì mã nguồn v1.1 chưa sửa.
- AIO Cycle: `DT02-CY-2` L1 (v1.0) và `DT02-CY-3` L2 (v1.1) giữ nguyên; `DT02-CY-4` đổi tên *L3 – Bổ sung TC-65..TC-89 (v1.1)*; `DT02-CY-5` (L4 “v1.2”) đã **Archive** (không xóa, vẫn khôi phục được); tạo mới **`DT02-CY-6` – L5 – UI Regression 136 TC (v1.1)** đang rỗng.

## Số lượng ca trên AIO sau khi nạp
- Ca cũ (bản có bước gọi API) **giữ nguyên** trong 6 thư mục cũ vì chúng mang lịch sử chạy L1/L2/L3. Ngày 20/12 AIO đang hiện 50 ca hoạt động (bộ cũ của gói trước là 64 ca).
- 4 người nạp 4 file × 34 ca = **136 ca mới** trong thư mục `UI_v3`. Nạp là **thêm mới**, không ghi đè, nên tổng trên AIO = số ca cũ + 136 (không phải 136).
- **Cycle L5 `DT02-CY-6` chứa đúng 136 ca mới** (mỗi người thêm 34 ca của mình). Cycle L1–L3 giữ nguyên ca cũ.
- Muốn màn hình Cases chỉ còn 136: chạy xong L5 thì chọn các ca cũ ➔ **Archive** (không Delete), lịch sử vẫn khôi phục được.

## Thứ tự làm
1. Mỗi người mở thư mục của mình, đọc `HUONG_DAN_L5_*.md`.
2. Bước 0 → dựng app v1.1-fixed + seed. Bước 1 → import 34 ca vào thư mục AIO `UI_v3`. Bước 2 → thêm ca vào Cycle `DT02-CY-6`.
3. Bước 3–4 → chạy tay, ghi Pass/Fail, link Bug. Bước 5 → gửi phiếu kết quả cho trưởng nhóm.

| Thư mục | Thành viên | Tag | Số ca | Mã ca | E2E | Có Selenium | Bug liên quan |
|---|---|---|---|---|---|---|---|
| `1_Nguyen_Quang_Binh_A48437` | Nguyễn Quang Bình (A48437) | `TV1` | 34 | TC-01..TC-10, TC-21..TC-32, TC-62..TC-64, TC-83..TC-89, TC-129..TC-130 | 3 | 7 | 3 |
| `2_Ta_Mai_Anh_A49567` | Tạ Mai Anh (A49567) | `TV4` | 34 | TC-11..TC-20, TC-58..TC-61, TC-65..TC-82, TC-135..TC-136 | 2 | 4 | 3 |
| `3_Nguyen_Nhat_Duy_A48746` | Nguyễn Nhất Duy (A48746) | `TV2` | 34 | TC-33..TC-42, TC-55..TC-57, TC-90..TC-108, TC-131..TC-132 | 2 | 4 | 14 |
| `4_Le_Xuan_Ninh_A45988` | Lê Xuân Ninh (A45988) | `TV3` | 34 | TC-43..TC-54, TC-109..TC-128, TC-133..TC-134 | 2 | 5 | 9 |

Mỗi thư mục gồm: `1_AIO_Cases_*_34TC.csv` (nạp vào AIO), `2_Phieu_Ket_Qua_L5_*.csv` (điền kết quả), `HUONG_DAN_L5_*.md/.txt`. File `.zip` cùng tên để gửi qua Zalo/Messenger.
