
"""Bảng giá rau củ trong ngày của Bách Hóa Xanh."""


def make_items():
    """Dữ liệu mẫu theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Kiểm tra giá hợp lệ."""
    try:
        price = int(text)
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    return price


def find_index(items, name):
    """Tìm vị trí mặt hàng không phân biệt hoa thường."""
    target = name.strip().casefold()

    for i, item in enumerate(items):
        if item[0].strip().casefold() == target:
            return i

    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối danh sách."""
    name = name.strip()

    if not name:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, name) != -1:
        raise ValueError("Mặt hàng đã có: " + name)

    price = check_price(price_text)
    items.append([name, price])

    return name


def update_price(items, name, price_text):
    """Cập nhật giá mặt hàng."""
    name = name.strip()
    index = find_index(items, name)

    if index == -1:
        raise ValueError("Không có mặt hàng " + name)

    price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = price

    return items[index][0], old_price, price


def sort_by_price(items):
    """Selection Sort trên bản sao, giá bằng nhau xếp theo tên."""
    result = [[item[0], item[1]] for item in items]
    n = len(result)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if (result[j][1], result[j][0].casefold()) < (
                result[min_index][1],
                result[min_index][0].casefold()
            ):
                min_index = j

        if min_index != i:
            result[i], result[min_index] = result[min_index], result[i]

    return result


def cheapest(items, k_text):
    """Lấy k mặt hàng có giá thấp nhất."""
    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(
            "Số mặt hàng phải từ 1 đến " + str(len(items))
        )

    if k < 1 or k > len(items):
        raise ValueError(
            "Số mặt hàng phải từ 1 đến " + str(len(items))
        )

    return sort_by_price(items)[:k]
