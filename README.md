# Web C2 Dashboard (Remote Management Tool)

Hệ thống quản lý máy từ xa dạng Web Dashboard, hỗ trợ điều khiển qua giao diện terminal tích hợp trên trình duyệt thông qua giao thức TCP Socket và Flask-SocketIO.

## 🚀 Tính năng chính
- **Web Dashboard:** Giao diện điều khiển nền web trực quan, thời gian thực.
- **Remote Shell:** Gửi lệnh CMD/PowerShell trực tiếp đến client và nhận kết quả phản hồi ngay trên trình duyệt.
- **Self-Destruct (Tự hủy):** Hỗ trợ lệnh dọn dẹp hệ thống, xóa dấu vết và tự thoát khi hoàn thành nhiệm vụ.
- **Multi-threaded:** Hỗ trợ lắng nghe kết nối đồng thời qua TCP.

---

## 🛠️ Hướng dẫn cài đặt và sử dụng

### 1. Yêu cầu hệ thống
- Python 3.x đã được cài đặt trên máy.

### 2. Cài đặt thư viện phụ thuộc
Mở Terminal/CMD tại thư mục chứa mã nguồn và chạy lệnh:
```bash
python -m pip install flask flask-socketio pyinstaller
Copy
3. Cấu hình và Chạy Web Server
Tạo file app.py và dán mã nguồn quản lý web vào.
Khởi động server quản lý:
python app.py
Copy
Mở trình duyệt web và truy cập: http://127.0.0.1:5000
4. Đóng gói Client thành .exe
Đảm bảo cấu hình địa chỉ IP máy chủ trong file client.py đã chính xác.
Chạy lệnh đóng gói bằng PyInstaller:
python -m PyInstaller --noconsole --onefile client.py
Copy
File thực thi hoàn chỉnh sẽ nằm trong thư mục dist/client.exe.
