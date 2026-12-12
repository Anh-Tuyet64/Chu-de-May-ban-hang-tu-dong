def sum(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a, b ):
    return a * b
def divide(a,b):
    return a / b

print("1. Phép cộng")
print("1. Phép trừ")
print("1. Phép nhân")
print("1. Phép chia")
while True: 
    n = int(input("Nhập lựa chọn (1 - 4): "))
    if n < 1 or n > 4:
        print("không tồn tại phép tính")
    else:
        break
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))

if n == 1:
    print("Kết quả phép cộng =", sum(a,b))
elif n == 2:
    print("Kết quả phép trừ =", subtract(a,b))
elif n ==3:
    print("Kết quả phép nhân =", multiply(a,b))
elif n == 4:
    if b == 0:
        print("Không thể chia cho không")
    else:
        print("Kết quả phép chia =", divide(a,b))
    