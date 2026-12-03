# str = "abcdba"

# print(f"Chuỗi ban đầu: {str}")
# print(f"Bỏ ký tự đầu và cuối: {str[1:-1]}")

""" Hàm kiểm tra 1 chuỗi có đối xứng hay không bằng đệ quy """
""" Chuỗi đối xứng:  abba  abcba  abcddcba """
def kiemtra_doixung(str):
    if len(str) <= 1:
        return True
    if str[0] != str[-1]:
        return False
    return kiemtra_doixung(str[1:-1])

str = input("Nhập vào 1 chuỗi cần kiểm tra: ")
if len(str)>1 and kiemtra_doixung(str):
    print(f"Chuỗi {str} là chuỗi đối xứng")
else:
    print(f"Chuỗi {str} không phải là chuỗi đối xứng")