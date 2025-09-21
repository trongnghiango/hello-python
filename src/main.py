import numpy as np

def main():
    """ Hàm chính để chạy ví dụ."""
    print("Chào mừng đến với môi trường phát triển Python với Dev Container và UV!")
    
    # Kiểm tra xem thư viện numpy đã được cài đặt và hoạt động chưa
    my_array = np.array([1, 2, 3])
    print(f"Một vector NumPy mẫu: {my_array}")
    print(f"Tổng của vector: {np.sum(my_array)}")

if __name__ == "__main__":
    main()
