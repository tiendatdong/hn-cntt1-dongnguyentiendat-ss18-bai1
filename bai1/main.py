
"""Chương trình menu bảng giá Bách Hóa Xanh."""

from bang_gia import make_items, add_item, update_price, sort_by_price, cheapest


def show_menu():
    """In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách mặt hàng."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (k, name, price))


def main():
    """Chạy chương trình menu."""
    items = make_items()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đang có %d mặt hàng. Tạm biệt!" % len(items))
            break

        if choice == "1":
            show_rows(sort_by_price(items))

        elif choice == "2":
            try:
                name = input("Tên mặt hàng: ")
                price = input("Giá (đồng/kg): ")

                added_name = add_item(items, name, price)
                print("Đã thêm " + added_name)

            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Lỗi: Dữ liệu nhập không hợp lệ")

        elif choice == "3":
            try:
                name = input("Tên mặt hàng: ")
                price = input("Giá (đồng/kg): ")

                item_name, old_price, new_price = update_price(
                    items, name, price
                )

                print(
                    "Đã đổi giá %s: %d -> %d"
                    % (item_name, old_price, new_price)
                )

            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Lỗi: Dữ liệu nhập không hợp lệ")

        elif choice == "4":
            try:
                k = input("Nhập số mặt hàng cần xem: ")
                rows = cheapest(items, k)
                show_rows(rows)

            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Lỗi: Dữ liệu nhập không hợp lệ")

        elif choice == "5":
            print("Đang có %d mặt hàng. Tạm biệt!" % len(items))
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
