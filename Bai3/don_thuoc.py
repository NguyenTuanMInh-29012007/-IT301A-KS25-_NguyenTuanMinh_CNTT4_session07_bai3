"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    amount_str = str(amount_text).strip()
    if not (amount_str.isdigit() and int(amount_str) > 0):
        raise ValueError("Số tiền phải là số nguyên dương")

    norm_code = code.strip().upper()
    if len(norm_code) == 6 and norm_code[:2] == "PC" and norm_code[2:].isdigit():
        order = [norm_code, "MOI", int(amount_text)]
        orders.append(order)
        return order
    else:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    norm_code = code.strip().upper()
    count_cancelled = 0
    for order in orders:
        if order[0] == norm_code and order[1] == "MOI":
            order[1] = "HUY"
            count_cancelled += 1

    if count_cancelled == 0:
        raise ValueError(f"Không có đơn {norm_code} đang chờ")
    return count_cancelled


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    count_done = 0
    list_cancelled = []
    assigns = 0

    for order in orders:
        if order[1] == "MOI":
            orders[count_done] = order
            count_done += 1
            assigns += 1
        else:
            list_cancelled.append(order)

    don_moi = count_done
    write = count_done

    for order in list_cancelled:
        orders[write] = order
        write += 1
        assigns += 1

    return don_moi, assigns


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    count_done = 0
    total = len(orders)

    for order in orders:
        if order[1] == "MOI":
            orders[count_done] = order
            count_done += 1

    orders[count_done:] = []

    return total - count_done



def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    total = len(orders)
    if total <= 1:
        return 0

    count = 1
    for i in range(1, total):
        if orders[i][0] != orders[count - 1][0]:
            orders[count] = orders[i]
            count += 1
    orders[count:] = []
    return total - count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right] , orders[left]
        left += 1
        right -= 1
