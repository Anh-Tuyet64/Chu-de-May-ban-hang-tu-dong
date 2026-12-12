# 1. Định nghĩa 4 hàm tính toán cơ bản

# Hàm tính tổng hai số a và b
def sum(a, b):
    return a + b

# Hàm tính hiệu hai số a và b
def subtract(a, b):
    return a - b

# Hàm tính tích hai số a và b
def multiply(a, b):
    return a * b

# Hàm tính thương hai số a và b
def divide(a, b):
    # Kiểm tra nếu số chia b bằng 0 thì không thể chia được
    if b == 0:
        return "Không thể chia cho 0"
    return a / b

# 2. Chương trình chính

# In ra danh sách các phép tính để người dùng dễ chọn
print("Chọn phép tính:")
print("1. Cộng (sum)")
print("2. Trừ (subtract)")
print("3. Nhân (multiply)")
print("4. Chia (divide)")

# Dùng vòng lặp while True để yêu cầu người dùng nhập lại nếu nhập sai
while True:
    # Nhập lựa chọn n từ bàn phím và chuyển sang kiểu số nguyên (int)
    n = int(input("Nhập lựa chọn n (1 - 4): "))

    # Kiểm tra điều kiện: nếu n < 1 hoặc n > 4 thì báo lỗi và lặp lại
    if n < 1 or n > 4:
        print("không tồn tại phép tính")
    else:
        # Nếu n hợp lệ (từ 1 đến 4) thì thoát khỏi vòng lặp
        break

# Nhập hai số a và b từ bàn phím (dùng float để tính được cả số thập phân)
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))

# 3. Gọi hàm tương ứng theo giá trị của n và in ra kết quả
if n == 1:
    ket_qua = sum(a, b)
    print(f"Kết quả phép cộng: {ket_qua}")
elif n == 2:
    ket_qua = subtract(a, b)
    print(f"Kết quả phép trừ: {ket_qua}")
elif n == 3:
    ket_qua = multiply(a, b)
    print(f"Kết quả phép nhân: {ket_qua}")
elif n == 4:
    ket_qua = divide(a, b)
    print(f"Kết quả phép chia: {ket_qua}")
