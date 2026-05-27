employee_count = int(input('Nhập số lượng nhân viên: '))
for employee in range(1, employee_count + 1):
    employee_name = input('\nNhập tên nhân viên: ')
    day_work = int(input('Nhập số ngày làm: '))

    if day_work < 0 or day_work > 22:
        print('Dữ liệu không hợp lệ')
        continue

    if day_work == 0:
        print('Nhân viên nghỉ toàn bộ tháng')
        continue

    print(f'{employee_name}: ', end='')

    for row in range(1):
        for star in range(day_work):
            print('*', end='')
    print()
    
    if day_work >= 18:
        print('Làm việc chăm chỉ')
    elif day_work < 10:
        print('Làm việc ít')
    else:
        print('Làm việc bình thường')