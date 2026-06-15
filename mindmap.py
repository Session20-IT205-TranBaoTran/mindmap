# ỨNG DỤNG CLEAN CODE & KIỂM SOÁT HỆ THỐNG (PYTHON)
# │
# ├── 1. NỀN TẢNG CLEAN CODE (Bài 1 & 2)
# │   ├── Thực trạng: Dirty Code (Mã bẩn) ➔ Gây "Code Smell", "Nợ kỹ thuật" (Technical Debt), hệ thống dễ sập khi scale.
# │   ├── Quy tắc đặt tên (Meaningful Names): 
# │   │   ├── Biến/Thuộc tính = Danh từ (Ví dụ: student_list)
# │   │   └── Hàm/Phương thức = Động từ (Ví dụ: calculate_net_payout)
# │   ├── Nguyên tắc thiết kế:
# │   │   ├── KISS: Giữ mọi thứ đơn giản, tránh phức tạp hóa.
# │   │   └── YAGNI: Chỉ làm những gì hiện tại cần, không làm tính năng dự phòng.
# │   └── Giải pháp: 
# │       ├── Refactoring: Tối ưu cấu trúc bên trong nhưng KHÔNG đổi kết quả đầu ra.
# │       ├── Guard Clauses: Dùng mệnh đề bảo vệ đầu hàm để loại bỏ if-else lồng nhau.
# │       └── Code Review: Quy trình tạo Pull Request ➔ Đánh giá chéo (Peer Review) ➔ Approval ➔ Merge.
# │
# ├── 2. PHÒNG NGỰ & THEO DÕI HỆ THỐNG (Bài 3 & 5)
# │   ├── Exception Handling (Quản lý ngoại lệ):
# │   │   ├── Triết lý EAFP: "Cứ làm đi, xin lỗi sau" (Đặt trong khối try-except).
# │   │   ├── Cấu trúc: Try (Chạy code) ➔ Except (Bắt lỗi) ➔ Else (Chạy khi không lỗi) ➔ Finally (Luôn chạy để dọn dẹp tài nguyên).
# │   │   └── Sai lầm cần tránh: Không dùng "Bare Except" (except: pass) vì nó âm thầm nuốt chửng mọi lỗi.
# │   └── Nhật ký hệ thống (Logging):
# │       ├── Thay thế hoàn toàn cho hàm print() (vốn bị mất dữ liệu khi restart server và tốn tài nguyên I/O).
# │       ├── 5 Cấp độ Log (Tăng dần): DEBUG (10) ➔ INFO (20) ➔ WARNING (30) ➔ ERROR (40) ➔ CRITICAL (50).
# │       ├── Cơ chế lọc: Cấu hình ở mức nào thì chỉ ghi nhận các log từ mức đó trở lên.
# │       └── Lưu ý bảo mật: Dùng `exc_info=True` trong except để bắt vết Call Stack; Tuyệt đối không ghi dữ liệu nhạy cảm (mật khẩu, OTP).
# │
# └── 3. CHẨN ĐOÁN LỖI & LỚP BẢO VỆ (Bài 4 & 6)
#     ├── Debug chuyên nghiệp (VS Code Debugger):
#     │   ├── Khu vực quản lý: Variables (Theo dõi biến), Watch (Lắng nghe biểu thức), Call Stack (Truy vết nguồn gốc hàm sập).
#     │   ├── Các nút điều hướng: Step Over (F10 - Đi qua), Step Into (F11 - Đi vào hàm), Step Out (Thoát hàm).
#     │   └── Công cụ nâng cao: Conditional Breakpoint (Dừng khi thỏa điều kiện vòng lặp lớn), Logpoint (Ghi log nhanh không đổi code).
#     └── Unit Testing (Kiểm thử đơn vị với Pytest):
#         ├── Vai trò: Lớp lá chắn bảo vệ, giúp tự tin Refactoring mà không sợ làm hỏng tính năng cũ.
#         # ├── Nguyên tắc Pytest: Hàm














