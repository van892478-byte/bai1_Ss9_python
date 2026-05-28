# 1. Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# 2. Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# 3. Chèn đơn hàng hỏa tốc vào đầu danh sách (index 0)
delivery_orders.insert(0, "GE000")

# 4. Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# 5. Xóa đơn hàng bị khách hủyơ
delivery_orders.remove("GE003-CANCEL")ơ

# 6. Lấy đơn hàng cuối cùng ra và HỨNG DỮ LIỆU vào biến transferred_order
transferred_order = delivery_orders.pop()ơ

# In kết quả kiểm tra
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)