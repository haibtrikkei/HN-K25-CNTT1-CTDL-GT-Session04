def kiemtra_nt(n):
    if n<2:
        return False
    for i in range (2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True

""" Hàm đệ quy kiểm tra số nguyên tố """
def kiemtra_nt_dequy(index, n):
    if n<2:
            return False
    if index>int(n**0.5)+1:
        return True    
    if n % index == 0:
        return False
    return kiemtra_nt_dequy(index+1, n)

number = int(input("Nhập vào 1 số nguyên cần kiểm tra: "))
if (kiemtra_nt_dequy(2, number)):
     print(f"Số {number} là số nguyên tố")
else:
     print(f"Số {number} không phải là số nguyên tố")