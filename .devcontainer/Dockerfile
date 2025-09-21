# Bắt đầu từ một image Python 3.11 chính thức, phiên bản slim gọn nhẹ
FROM python:3.11-slim

# Cài đặt 'curl' để tải script cài đặt uv, sau đó cài đặt uv
# Dọn dẹp cache của apt để giữ image nhỏ gọn
RUN apt-get update && apt-get install -y curl && \
    curl -LsSf https://astral.sh/uv/install.sh | sh && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Tạo một thư mục làm việc bên trong container
WORKDIR /app

# Sao chép tất cả các file từ thư mục dự án của bạn vào thư mục làm việc trong container
# Bước này sẽ sao chép 'requirements.txt' và thư mục 'src' vào
COPY . .

# Lệnh này giữ cho container tiếp tục chạy để VS Code có thể kết nối vào
# Nếu không có lệnh này, container sẽ chạy và thoát ngay lập tức.
CMD ["sleep", "infinity"]
