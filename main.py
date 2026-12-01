
from don_hang import (
    make_orders,
    calculate_total_cod,
    add_order,
    find_order,
    count_by_district
)


def format_money(amount):
    """Định dạng tiền có dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu():
    """Hiển thị menu chính."""
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Hiển thị danh sách đơn hàng và tổng tiền."""

    for index, order in enumerate(orders, start=1):
        code, recipient, district, cod = order

        print(
            f"{index}. {code} | {recipient} | "
            f"{district} | {format_money(cod)}"
        )

    total = calculate_total_cod(orders)

    print(
        f"Tổng: {len(orders)} đơn, "
        f"thu hộ {format_money(total)}"
    )


def handle_add_order(orders):
    """Nhập thông tin và thêm đơn hàng."""

    code = input("Nhập mã đơn: ")
    recipient = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod = input("Nhập tiền thu hộ: ")

    try:
        add_order(orders, code, recipient, district, cod)

        code = code.strip().upper()

        print(
            f"Đã thêm đơn {code}. "
            f"Hiện có {len(orders)} đơn."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_find_order(orders):
    """Tra cứu đơn hàng theo mã."""

    code = input("Nhập mã đơn: ").strip().upper()

    order, comparisons = find_order(orders, code)

    if order is None:
        print(
            f"Không tìm thấy đơn {code} "
            f"(đã so sánh {comparisons} mã)."
        )

    else:
        print(
            f"Tìm thấy: {order[0]} | "
            f"{order[1]} | {order[2]} | "
            f"{format_money(order[3])} "
            f"(đã so sánh {comparisons} mã)."
        )


def handle_count_district(orders):
    """Đếm số đơn hàng theo quận."""

    district = input("Nhập tên quận: ").strip()

    count = count_by_district(orders, district)

    print(f"Quận {district} có {count} đơn.")


def main():
    """Chương trình menu chính."""

    orders = make_orders()

    while True:

        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_orders(orders)

        elif choice == "2":
            handle_add_order(orders)

        elif choice == "3":
            handle_find_order(orders)

        elif choice == "4":
            handle_count_district(orders)

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
