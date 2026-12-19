# Tạ Mai Anh (A49567) • Hướng dẫn Jira và AIO Tests

[Mở bảng DT02](https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38) · [Dashboard](https://zshuriken579-1795577654547.atlassian.net/jira/dashboards/10034)

Các CSV tổng là danh mục đối chiếu. Trước khi nhập, tìm từng mã trong dự án bằng JQL, ví dụ `project = DT02 AND (labels = "YC-06" OR summary ~ "YC-06")`. Nếu đã có, cập nhật nội dung trên đúng thẻ. Chỉ nhập các dòng còn thiếu. Giữ mã Jira do hệ thống cấp. Các mã trong Excel ngoài 8 Story của Mai Anh cần đối chiếu. Cột Requirements chỉ điền khi có ánh xạ trong nhật ký. Không dùng phép cộng số thứ tự để suy ra mã.

## 1. Cập nhật 12 Story
YC-06, YC-07, YC-08, YC-09, YC-10, YC-28, YC-29, YC-30, YC-34, YC-35, YC-36, YC-39

Mở Create → Story. Sao chép Summary, Description, Priority và từng nhãn từ file 1. Chọn Assignee là chính mình. Lưu và ghi mã DT02 thực tế vào cột I của sheet 02.

## 2. Quản lý 32 ca kiểm thử
TC-11, TC-12, TC-13, TC-14, TC-15, TC-16, TC-17, TC-18, TC-19, TC-20, TC-58, TC-59, TC-60, TC-61, TC-65, TC-66, TC-67, TC-68, TC-69, TC-70, TC-71, TC-72, TC-73, TC-74, TC-75, TC-76, TC-77, TC-78, TC-79, TC-80, TC-81, TC-82

Trong Apps → AIO Tests → Cases, tìm mã TC trong tiêu đề. Với ca mới, dùng Import cases → File, chọn CSV số 2 chỉ chứa dòng mới. Ghép Title với tiêu đề, Pre-condition với điều kiện, Step với các bước, Data với dữ liệu và Expected Result với kết quả mong đợi. Bổ sung Requirements theo mã YC ở Description sau khi kiểm tra Story. Xem trước rồi nhập. Mở lại một ca để kiểm tra dấu tiếng Việt và liên kết.

## 3. Đối chiếu 1 lỗi
BUG-06

Dùng Create → Bug cho lỗi còn thiếu trong file 3. Gắn Relates to tới Story liên quan, thêm ảnh hoặc báo cáo theo đường dẫn trong Description. BUG-05 và BUG-09 đến BUG-24 đã được sửa trên v1.2. Đối chiếu sheet 13 và reports/bao_cao_chay/L4_Django.xml trước khi cập nhật Jira. Chỉ chuyển Done sau khi đối chiếu bản sửa và kết quả kiểm tra lại.

## 4. Ghi kết quả
Trong AIO Tests → Cycles, dùng chung L1 Baseline, L2 Regression và L3 Extension. Bình tạo một lần nếu thiếu. L1 và L2 dùng TC-01 đến TC-64, L3 dùng TC-65 đến TC-128. Lọc file 4 theo lượt, tìm đúng TC, ghi Pass hoặc Fail theo cột G, thêm quan sát cột F và liên kết lỗi ở cột H. Đây là phân công đối chiếu theo người viết, giữ tên người thực thi gốc. Không đánh dấu ca chưa có bằng chứng.

## Riêng Mai Anh
Theo nhật ký cũ, DT02-53 đến 60, 14 ca và DT02-61 đã có. Kiểm tra lại trước khi dùng file 6 cho YC-34, 35, 36, 39 và file 5 cho 18 ca bổ sung. Đối chiếu TC-12 với BUG-08 do Bình quản lý. Trên Dashboard dùng bộ lọc project = DT02 AND issuetype = Bug, thống kê theo trạng thái và mức ưu tiên.

- [YC-06 · DT02-53](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-53)
- [YC-07 · DT02-54](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-54)
- [YC-08 · DT02-55](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-55)
- [YC-09 · DT02-56](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-56)
- [YC-10 · DT02-57](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-57)
- [YC-28 · DT02-58](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-58)
- [YC-29 · DT02-59](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-59)
- [YC-30 · DT02-60](https://zshuriken579-1795577654547.atlassian.net/browse/DT02-60)