# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1  |Không |Hiển thị danh sách |Không |
|2|Int, Str|Hiển thị đơn được thêm |mã PC + 4 số, số tiền phải là số nguyên dương|
|3|Str|Hiển thị số đơn HUY|đơn không tồn tại, ngay từ đầu đã là trạng thái HUY|
|4|Str|Menu phụ có 3 chức năng nhỏ|Danh sách rỗng, 1 đơn vẫn chạy bình thường, nhập ngoài 1-3, lựa chọn không hợp lệ|
|5|Không|"Đã chốt danh sách đơn. Tạm biệt!" và thoát|Nhập ngoài 1-5, lựa chọn không hợp lệ|

## 2. Luồng chương trình

1. Khởi tạo danh sách `orders = make_orders()` gồm 9 đơn mẫu
2. Lặp vô hạn (`while True`):
   * In menu chính (`1` đến `5`) và đọc lựa chọn `choice`
   * **Nếu `choice == "1"`:** Gọi `show_orders(orders)` để in từng đơn theo định dạng `<i>. <mã> | <trạng thái> | <tiền>` và dòng tổng; nếu rỗng thì in `"Chưa có đơn nào."`
   * **Nếu `choice == "2"`:** Đọc mã đơn và chuỗi số tiền -> gọi `add_order(orders, code, amount_text)`. Nếu hợp lệ thì thêm vào cuối `orders` và báo thành công; nếu lỗi thì bắt `ValueError` và in `"Lỗi: <thông báo>"`
   * **Nếu `choice == "3"`:** Đọc mã đơn -> gọi `cancel_order(orders, code)` để chuyển mọi đơn có mã đó từ `"MOI"` sang `"HUY"`. Nếu không có đơn nào đang chờ thì bắt `ValueError` và in `"Lỗi: Không có đơn <MÃ> đang chờ"`
   * **Nếu `choice == "4"`:** Gọi `clean_menu(orders)` in menu phụ (`1`, `2`, `3`):
     * `"1"` -> gọi `drop_cancelled(orders)` (dồn đơn `"MOI"` lên đầu, cắt đuôi bằng slice `orders[k:] = []`)
     * `"2"` -> gọi `merge_duplicates(orders)` (giữ phần tử đầu của mỗi nhóm trùng liền nhau, cắt đuôi bằng slice `orders[k:] = []`)
     * `"3"` -> gọi `reverse_in_place(orders)` (hai con trỏ `left`, `right` đổi chỗ từ hai đầu vào giữa)
     * Khác -> in `"Lựa chọn không hợp lệ."`
   * **Nếu `choice == "5"`:** In `"Đã chốt danh sách đơn. Tạm biệt!"` và thoát vòng lặp
   * **Nếu khác `1-5`:** In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."`

## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 (PC1001, MOI) | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 1 (PC1002, HUY) | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 2 (PC1003, MOI) | 1 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 (PC1003, MOI) | 2 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 3 |
| 4 (PC1004, HUY) | 3 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 3 |
| 5 (PC1005, MOI) | 3 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 6 (PC1005, MOI) | 4 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 5 |
| 7 (PC1005, MOI) | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 6 |
| 8 (PC1006, MOI) | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1005, PC1006 | 7 |
| Ghi PC1002 (HUY) | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1006 | 8 |
| Ghi PC1004 (HUY) | 8 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 9 |

Trả về: (7, 9)

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp |Nhiều lần dịch phần tử từ phía sau  |O(n^2) |
| Dồn tại chỗ |0 lần giao dịch trong vòng lặp |O(n) |
