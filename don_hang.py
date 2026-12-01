
from copy import deepcopy


SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao danh sách đơn hàng mẫu."""
    return deepcopy(SAMPLE_ORDERS)


def calculate_total_cod(orders):
    """Tính tổng tiền thu hộ của tất cả đơn hàng."""
    total = 0
    for order in orders:
        total += order[3]
    return total


def add_order(orders, code, recipient, district, cod):
    """
    Thêm đơn hàng mới vào danh sách.

    Kiểm tra:
    - Mã đơn không được để trống.
    - Mã đơn không được trùng.
    - Người nhận không được để trống.
    - Quận không được để trống.
    - Tiền thu hộ phải là số nguyên không âm.
    """

    code = str(code).strip().upper()
    recipient = str(recipient).strip()
    district = str(district).strip()

    if not code:
        raise ValueError("Mã đơn không được để trống.")

    for order in orders:
        if order[0].strip().upper() == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại.")

    if not recipient:
        raise ValueError("Người nhận không được để trống.")

    if not district:
        raise ValueError("Quận không được để trống.")

    if isinstance(cod, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    if isinstance(cod, int):
        cod_value = cod
    elif isinstance(cod, str) and cod.strip().isdigit():
        cod_value = int(cod.strip())
    else:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    if cod_value < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    orders.append([code, recipient, district, cod_value])


def find_order(orders, code):
    """
    Tìm đơn hàng theo mã bằng Linear Search.
    Trả về:
    (đơn hàng tìm thấy, số lần so sánh)
    Nếu không tìm thấy:
    (None, số lần so sánh)
    """

    code = str(code).strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1

        if order[0].strip().upper() == code:
            return order, comparisons

    return None, comparisons


def count_by_district(orders, district):
    """Đếm số đơn theo quận, không phân biệt hoa thường."""

    district = str(district).strip().casefold()
    count = 0

    for order in orders:
        if order[2].strip().casefold() == district:
            count += 1

    return count
