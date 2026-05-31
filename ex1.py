# input: tổng tiền ban đầu

# output: số tiền thực tế khách phải trả

# process:
    # tính số tiền được giảm giá theo điều kiện (if- else), công thức = tổng tiền ban đầu x 0.1
    # số tiền thực tế khách phải trả = tổng số tiền ban đầu - số tiền được giảm giá


total_money = int(input("Nhap tong so tien: "))
if total_money > 500000:
    discount = total_money*0.1
else:
    discount = 0

price = total_money - discount
print(f"so tien sau khi duoc giam la: {discount}")
print(f"so tien khach phai tra la: {price} VND")