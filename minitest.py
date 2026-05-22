# câu 1:
price = int(input('mời người dùng nhập đơn giá: '))
quantity = int(input('mời người dùng nhập số lượng muốn mua: '))

total = price * quantity

if total >= 1000000:
    discount = total * 0.1
else:
    discount = 0

total_after = total - discount

print(f'số tiền cuối cùng phải thanh toán là: {total_after} VND')


# câu 2
attempt = 1
while True:
    password = input('Vui lòng nhập mật khẩu: ')
    if password == '123456':
        print('đăng nhập thành công!')
        break
    else:
        print('nhập sai mật khẩu, vui lòng nhập lại')
        attempt += 1
    if attempt > 3:
        print('tài khoản của bạn đã bị khóa')
        break
print('chương trình kết thúc')



# câu 3
total = 0
count = 0
while True:
    total_product = int(input('nhập tổng số lượng sản phẩm: '))
        
    if total_product < 0:
        print('số lương không hợp lệ, bỏ qua thùng này')
        continue
    elif total_product == 0:
        break
    else:
        total += total_product   
        count += 1
print(f'tổng số thùng hàng đã đếm {count}')
print(f'tổng số lượng sản phầm thu được {total}')
        