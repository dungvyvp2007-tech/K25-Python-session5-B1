branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3

ket_qua = ''
for branch in range(1,branch_count + 1):
        print(f'Chi nhánh {branch}:')
        for month in range (1,month_count + 1):
            revenue = int(input(f'Tháng {month}: '))
            ket_qua += f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n'

print('------------------ Kết quả ------------------')
print(ket_qua)
        