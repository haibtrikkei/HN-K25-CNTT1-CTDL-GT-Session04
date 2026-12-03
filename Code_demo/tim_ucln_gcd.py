def greatest_common_divisor(a,b):
    if a%b == 0:
        return b
    return greatest_common_divisor(b, a%b)

print(f"Ước chung lớn nhất (16,4) = {greatest_common_divisor(16,4)}")
print(f"Ước chung lớn nhất (26,4) = {greatest_common_divisor(26,4)}")