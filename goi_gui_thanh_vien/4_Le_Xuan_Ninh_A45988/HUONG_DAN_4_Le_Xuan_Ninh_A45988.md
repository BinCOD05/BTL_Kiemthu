# Lê Xuân Ninh (A45988) • Hướng dẫn Jira và AIO Tests

[Mở bảng DT02](https://zshuriken579-1795577654547.atlassian.net/jira/software/projects/DT02/boards/38) · [Dashboard](https://zshuriken579-1795577654547.atlassian.net/jira/dashboards/10034)

Các CSV tổng là danh mục đối chiếu. Trước khi nhập, tìm từng mã trong dự án bằng JQL, ví dụ `project = DT02 AND (labels = "YC-06" OR summary ~ "YC-06")`. Nếu đã có, cập nhật nội dung trên đúng thẻ. Chỉ nhập các dòng còn thiếu. Giữ mã Jira do hệ thống cấp. Các mã trong Excel ngoài 8 Story của Mai Anh cần đối chiếu. Cột Requirements chỉ điền khi có ánh xạ trong nhật ký. Không dùng phép cộng số thứ tự để suy ra mã.

## 1. Cập nhật 8 Story
YC-20, YC-21, YC-22, YC-23, YC-24, YC-25, YC-41, YC-42

Mở Create → Story. Sao chép Summary, Description, Priority và từng nhãn từ file 1. Chọn Assignee là chính mình. Lưu và ghi mã DT02 thực tế vào cột I của sheet 02.

## 2. Quản lý 32 ca kiểm thử
TC-43, TC-44, TC-45, TC-46, TC-47, TC-48, TC-49, TC-50, TC-51, TC-52, TC-53, TC-54, TC-109, TC-110, TC-111, TC-112, TC-113, TC-114, TC-115, TC-116, TC-117, TC-118, TC-119, TC-120, TC-121, TC-122, TC-123, TC-124, TC-125, TC-126, TC-127, TC-128

Trong Apps → AIO Tests → Cases, tìm mã TC trong tiêu đề. Với ca mới, dùng Import cases → File, chọn CSV số 2 chỉ chứa dòng mới. Ghép Title với tiêu đề, Pre-condition với điều kiện, Step với các bước, Data với dữ liệu và Expected Result với kết quả mong đợi. Bổ sung Requirements theo mã YC ở Description sau khi kiểm tra Story. Xem trước rồi nhập. Mở lại một ca để kiểm tra dấu tiếng Việt và liên kết.

## 3. Đối chiếu 8 lỗi
BUG-01, BUG-02, BUG-03, BUG-04, BUG-21, BUG-22, BUG-23, BUG-24

Dùng Create → Bug cho lỗi còn thiếu trong file 3. Gắn Relates to tới Story liên quan, thêm ảnh hoặc báo cáo theo đường dẫn trong Description. BUG-05 và BUG-09 đến BUG-24 đã được sửa trên v1.2. Đối chiếu sheet 13 và reports/bao_cao_chay/L4_Django.xml trước khi cập nhật Jira. Chỉ chuyển Done sau khi đối chiếu bản sửa và kết quả kiểm tra lại.

## 4. Ghi kết quả
Trong AIO Tests → Cycles, dùng chung L1 Baseline, L2 Regression và L3 Extension. Bình tạo một lần nếu thiếu. L1 và L2 dùng TC-01 đến TC-64, L3 dùng TC-65 đến TC-128. Lọc file 4 theo lượt, tìm đúng TC, ghi Pass hoặc Fail theo cột G, thêm quan sát cột F và liên kết lỗi ở cột H. Đây là phân công đối chiếu theo người viết, giữ tên người thực thi gốc. Không đánh dấu ca chưa có bằng chứng.

