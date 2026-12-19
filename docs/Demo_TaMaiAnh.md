# Demo tìm sách • Tạ Mai Anh • 3 phút

1. **0:00–0:30** Mở [trang đăng nhập](http://127.0.0.1:8050/login/). Dùng tài khoản mẫu `docgia01` và mật khẩu `DocGia@12345`. Khi thấy Dashboard, vào [Browse Books](http://127.0.0.1:8050/books/).
2. **0:30–1:15** Gõ `Clean Code` vào ô tìm kiếm rồi nhấn Enter. Đối chiếu hai tên sách **Clean Code: A Handbook of Agile Software Craftsmanship** và **The Clean Coder**. Giải thích rằng hệ thống tìm theo chuỗi con nên cả hai tên đều khớp.
3. **1:15–2:00** Thay bằng `zzDT02000`. Mong đợi thông báo **No books found.** và không còn thẻ sách cũ. Xóa từ khóa rồi tìm lại để khôi phục danh mục.
4. **2:00–3:00** Mở sheet 06, lọc TC-58 để so sánh BUG-06 ở L1 và L2. Mở sheet 10 và kết luận bằng lời bên dưới.

“L1 đạt 54/64 ca. L2 chạy lại cùng bộ và đạt 63/64. L3 kiểm tra 64 ca mới và đạt 47/64. Trong 17 ca trượt ở L3, TC-122 gặp lại BUG-05, 16 ca còn lại phát hiện lỗi mới. Chưa phát hành v1.1. Trong 17 lỗi đang mở có 3 lỗi Critical và 4 lỗi High. Ưu tiên sửa BUG-13, BUG-14 và BUG-15 trước khi kiểm tra lại trên v1.2.”

Để bật lại web trong PowerShell tại thư mục Kiểm thử, chạy `_venv\Scripts\python.exe BTL_Kiemthu\sut\manage.py runserver 127.0.0.1:8050 --noreload`. Dùng dữ liệu mẫu sẵn có. Không chạy lại seed trên dữ liệu cần giữ.
