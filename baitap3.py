#n = int(input("Nhập số n: "))
#print(f"Bảng cửu chương {n}")
#for i in range(1,11):
#    print(f"{n} x {i} = {n*i}")

def bang_cuu_chuong(n):
    for i in range(1,11):
        ket_qua = n*i
        print(f"{n} x {i} = {ket_qua}")
n = int(input("Nhập số n: "))
bang_cuu_chuong(n)
