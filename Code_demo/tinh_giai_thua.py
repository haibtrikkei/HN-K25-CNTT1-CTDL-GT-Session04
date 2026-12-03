def giaithua(n):
    if n<=1:
        return 1
    return n * giaithua(n-1)

number = int(input("Nhập vào 1 số nguyên dương: "))
if not number:
    print("Phải nhập vào dữ liệu")
else:
    print(f"{number} != {giaithua(number)}")