# branch_count = int(input('Nhập số lượng chi nhánh: '))
# month_count = 3

# for month in range (1, month_count + 1):
#     for branch in range (1, branch_count + 1):
#         revenue = int(input(f'Nhập doanh thu chi nhánh {branch}, tháng {month}: '))

# print('--- KẾT QUẢ ---')
# for month in range (1, month_count + 1):
#     for branch in range (1, branch_count + 1):
#         print(f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng')

# (1) Phân tích lỗi
# Vì sao cách duyệt này khiến báo cáo không gom dữ liệu theo từng chi nhánh?
# bởi vì vòng lặp bên trong đang lặp theo chi nhánh và bọc ngoài nó là lặp theo tháng
# thành ra nó sẽ gom theo tháng thay vì theo từng chi nhánh
# Theo yêu cầu nghiệp vụ, vòng lặp ngoài nên duyệt theo chi nhánh hay theo tháng?
# theo yêu cầu thì vòng lặp ngoài nên duyệt theo chi nhánh
# Vòng lặp trong nên duyệt theo chi nhánh hay theo tháng? vòng lặp trong thì duyệt theo tháng


# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống báo cáo chính xác theo quy định nghiệp vụ
branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3
result = ''
print('--- KẾT QUẢ ---')
for branch in range (1, branch_count + 1):
    for month in range (1, month_count + 1):
        revenue = int(input(f'Nhập doanh thu chi nhánh {branch}, tháng {month}: '))
        result = result + (f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng \n')
print(result)