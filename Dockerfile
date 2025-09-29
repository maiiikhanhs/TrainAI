# Sử dụng image Python gọn nhẹ
FROM python:3.9-slim

# Đặt thư mục làm việc bên trong container là /app
WORKDIR /app

# Sao chép file requirements vào trước để tận dụng cache
COPY requirements.txt .

# Cài đặt các thư viện cần thiết
RUN pip install --no-cache-dir -r requirements.txt

# Sao chép toàn bộ code và dữ liệu vào container
COPY . .

# Cho Docker biết container sẽ lắng nghe trên cổng 5000
EXPOSE 5000

# Lệnh để khởi động server khi container chạy
CMD ["python", "server.py"]