students = [
    {"s01","Nguyễn Văn Cường","CNTT1","K25"},
    {"s02","Phạm Văn Bình","CNTT1","K25"},
    {"s03","Nguyễn Tiến Công","CNTT2","K25"},
    {"s04","Trần Mạnh Hùng","CNTT2","K25"},
    {"s05","Lê Khánh Huyền","CNTT1","K25"},
    {"s06","Trần Văn Mạnh","CNTT1","K25"},
    {"s07","Nguyễn Đức Giang","CNTT1","K25"}
]

"""Viết hàm hiển thị danh sách bằng đệ quy"""
def duyet_ds(students):
    if not students:
        return
    print(students[0])
    duyet_ds(students[1:])

duyet_ds(students)
    

