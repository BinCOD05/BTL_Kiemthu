# Nguyễn Nhất Duy (A48746) • Hướng dẫn Jira và AIO Tests

[Mở bảng DT02](https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38) · [Dashboard](https://zshuriken579-1795577654547.atlassian.net/jira/dashboards/10034)

Các CSV tổng là danh mục đối chiếu. Trước khi nhập, tìm từng mã trong dự án bằng JQL, ví dụ `project = DT02 AND (labels = "YC-06" OR summary ~ "YC-06")`. Nếu đã có, cập nhật nội dung trên đúng thẻ. Chỉ nhập các dòng còn thiếu. Giữ mã Jira do hệ thống cấp. Các mã trong Excel ngoài 8 Story của Mai Anh cần đối chiếu. Cột Requirements chỉ điền khi có ánh xạ trong nhật ký. Không dùng phép cộng số thứ tự để suy ra mã.

## 1. Cập nhật 11 Story
YC-16, YC-17, YC-18, YC-19, YC-26, YC-27, YC-37, YC-38, YC-43, YC-44, YC-45

Mở Create → Story. Sao chép Summary, Description, Priority và từng nhãn từ file 1. Chọn Assignee là chính mình. Lưu và ghi mã DT02 thực tế vào cột I của sheet 02.

## 2. Quản lý 32 ca kiểm thử
TC-33, TC-34, TC-35, TC-36, TC-37, TC-38, TC-39, TC-40, TC-41, TC-42, TC-55, TC-56, TC-57, TC-90, TC-91, TC-92, TC-93, TC-94, TC-95, TC-96, TC-97, TC-98, TC-99, TC-100, TC-101, TC-102, TC-103, TC-104, TC-105, TC-106, TC-107, TC-108

Trong Apps → AIO Tests → Cases, tìm mã TC trong tiêu đề. Với ca mới, dùng Import cases → File, chọn CSV số 2 chỉ chứa dòng mới. Ghép Title với tiêu đề, Pre-condition với điều kiện, Step với các bước, Data với dữ liệu và Expected Result với kết quả mong đợi. Bổ sung Requirements theo mã YC ở Description sau khi kiểm tra Story. Xem trước rồi nhập. Mở lại một ca để kiểm tra dấu tiếng Việt và liên kết.

## 3. Đối chiếu 12 lỗi
BUG-05, BUG-07, BUG-09, BUG-10, BUG-11, BUG-12, BUG-13, BUG-14, BUG-15, BUG-17, BUG-19, BUG-20

Dùng Create → Bug cho lỗi còn thiếu trong file 3. Gắn Relates to tới Story liên quan, thêm ảnh hoặc báo cáo theo đường dẫn trong Description. BUG-05 và BUG-09 đến BUG-24 đã được sửa trên v1.2. Đối chiếu sheet 13 và reports/bao_cao_chay/L4_Django.xml trước khi cập nhật Jira. Chỉ chuyển Done sau khi đối chiếu bản sửa và kết quả kiểm tra lại.

## 4. Ghi kết quả
Trong AIO Tests → Cycles, dùng chung L1 Baseline, L2 Regression và L3 Extension. Bình tạo một lần nếu thiếu. L1 và L2 dùng TC-01 đến TC-64, L3 dùng TC-65 đến TC-128. Lọc file 4 theo lượt, tìm đúng TC, ghi Pass hoặc Fail theo cột G, thêm quan sát cột F và liên kết lỗi ở cột H. Đây là phân công đối chiếu theo người viết, giữ tên người thực thi gốc. Không đánh dấu ca chưa có bằng chứng.

