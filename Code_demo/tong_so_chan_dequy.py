def tongsochan(n):
    if n<=1:
        return 0
    if n%2 == 0:
        return n + tongsochan(n-1)
    else:
        return tongsochan(n-1)

print(f"Tổng số chẵn từ 1 đến 10: {tongsochan(10)}")