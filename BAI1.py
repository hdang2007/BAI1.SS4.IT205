total_count = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if (total_count >= 500000):
    sale = total_count * 10 / 100
else:
    print("mơ mới giảm giá cho mày")
    sale = 0

pay = total_count - sale

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", sale, "VND")
print("Tổng tiền khách phải trả:",pay, "VND")