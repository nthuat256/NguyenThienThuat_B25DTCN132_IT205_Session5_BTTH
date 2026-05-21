so_luong = int(input("Nhập số lượng nhân viên: "))
for i in range(1,so_luong+1):
    full_name=input('nhập tên nhân viên: ')
    so_ngay = int(input("Số ngày đi làm: "))
    if so_ngay >22 or so_ngay < 0:
        print('dữ liệu không hợp lệ')
        continue
    print(f'{full_name}:{'*'*so_ngay}')
    if so_ngay == 0:
        print('In nhân viên nghỉ toàn bộ tháng')
    elif so_ngay >= 18:
        print('Làm việc chăm chỉ')
    elif so_ngay < 10:
        print('Làm việc ít')
    else:
        print('Làm việc bình thường')
    

