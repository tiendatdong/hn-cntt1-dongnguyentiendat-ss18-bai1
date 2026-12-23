# PHÂN TÍCH VÀ THIẾT KẾ – BÁCH HÓA XANH PRICE BOARD CLI

## 1. Phân tích yêu cầu

### 1.1. Dữ liệu đầu vào

Mỗi mặt hàng được biểu diễn bằng một list gồm hai phần tử:

`[tên mặt hàng, giá (đồng/kg)]`

Dữ liệu mẫu gồm 5 mặt hàng:

- Cải ngọt: 18.000 đồng/kg
- Cà chua: 25.000 đồng/kg
- Hành lá: 8.000 đồng/kg
- Khoai tây: 32.000 đồng/kg
- Cà rốt: 22.000 đồng/kg

Tên mặt hàng không phân biệt chữ hoa, chữ thường và bỏ khoảng trắng hai đầu.

Giá hợp lệ là số nguyên từ 1.000 đến 500.000.

### 1.2. Input/Output từng chức năng

| Chức năng         | Input        | Output                             |
| ----------------- | ------------ | ---------------------------------- |
| Xem bảng giá      | Không có     | Danh sách tăng dần theo giá        |
| Thêm mặt hàng     | Tên, giá     | Thông báo thêm thành công hoặc lỗi |
| Đổi giá           | Tên, giá mới | Tên, giá cũ, giá mới               |
| Xem k món rẻ nhất | Số lượng k   | Danh sách k món rẻ nhất            |
| Thoát             | Lựa chọn 5   | In số mặt hàng và kết thúc         |

### 1.3. Xử lý các trường hợp đặc biệt

- Tên trùng nhau nhưng khác chữ hoa, chữ thường: báo mặt hàng đã có.
- Tên rỗng hoặc chỉ chứa khoảng trắng: báo lỗi tên.
- Giá nhỏ hơn 1.000 hoặc lớn hơn 500.000: báo lỗi giá.
- Giá là số thập phân, chữ hoặc chuỗi rỗng: báo lỗi giá.
- Ba mặt hàng cùng giá: sắp xếp theo tên.
- Danh sách rỗng: Selection Sort trả về danh sách rỗng.
- Số lượng k không hợp lệ: báo lỗi và tiếp tục chương trình.
- Không tìm thấy mặt hàng khi đổi giá: báo lỗi không có mặt hàng.

## 2. Phân tích thiết kế chương trình

### 2.1. Các hàm nghiệp vụ

| Hàm               | Nhiệm vụ                |
| ----------------- | ----------------------- |
| `make_items()`    | Tạo dữ liệu mẫu         |
| `check_price()`   | Kiểm tra giá hợp lệ     |
| `find_index()`    | Tìm vị trí mặt hàng     |
| `add_item()`      | Thêm mặt hàng           |
| `update_price()`  | Đổi giá                 |
| `sort_by_price()` | Selection Sort tăng dần |
| `cheapest()`      | Lấy k mặt hàng rẻ nhất  |

Các hàm nghiệp vụ chỉ xử lý dữ liệu, không sử dụng `input()` và `print()`.

### 2.2. Luồng chương trình

1. Khởi tạo danh sách mặt hàng.
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu dữ liệu sai, hiển thị thông báo lỗi.
6. Quay lại menu chính.
7. Nếu chọn 5, in số mặt hàng và kết thúc.

## 3. Giải thuật Selection Sort

### 3.1. Ý tưởng

Selection Sort tìm phần tử nhỏ nhất trong phần chưa được sắp xếp, sau đó đổi chỗ với phần tử đầu tiên của phần đó.

Trong bài này, tiêu chí so sánh gồm:

- Ưu tiên giá thấp hơn.
- Nếu giá bằng nhau, ưu tiên tên theo thứ tự chữ cái.

Thuật toán thực hiện trên bản sao dữ liệu để không làm thay đổi danh sách gốc.

### 3.2. Các bước thực hiện

- B1: Sao chép từng cặp tên và giá vào danh sách mới.
- B2: Xác định vị trí phần tử nhỏ nhất.
- B3: Duyệt phần chưa sắp xếp.
- B4: So sánh giá, nếu bằng nhau thì so sánh tên.
- B5: Tìm được phần tử nhỏ nhất thì đổi chỗ với phần tử đầu phần chưa sắp xếp.
- B6: Lặp lại cho đến khi danh sách được sắp xếp hoàn chỉnh.
- B7: Trả về danh sách mới.

### 3.3. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[Khởi tạo i = 0]
    C --> D{i < n - 1?}
    D -- Không --> K[Trả về danh sách mới]
    D -- Có --> E[min_index = i]
    E --> F[j = i + 1]
    F --> G{j < n?}
    G -- Không --> H{min_index != i?}
    G -- Có --> I[So sánh giá và tên]
    I --> J[Cập nhật min_index nếu cần]
    J --> L[j = j + 1]
    L --> G
    H -- Có --> M[Đổi chỗ hai phần tử]
    H -- Không --> N[i = i + 1]
    M --> N
    N --> D
    K --> O([Kết thúc])
```

## 4. Chạy tay Selection Sort với 5 mặt hàng

Dữ liệu ban đầu:

`[Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000]`

**Ban đầu:**

`[Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000]`

**Lượt 1:**

Tìm giá nhỏ nhất là Hành lá: 8.000.

Đổi chỗ Hành lá với Cải ngọt.

`[Hành lá 8000, Cà chua 25000, Cải ngọt 18000, Khoai tây 32000, Cà rốt 22000]`

**Lượt 2:**

Tìm giá nhỏ nhất trong phần còn lại là Cải ngọt: 18.000.

Đổi chỗ Cải ngọt với Cà chua.

`[Hành lá 8000, Cải ngọt 18000, Cà chua 25000, Khoai tây 32000, Cà rốt 22000]`

**Lượt 3:**

Tìm giá nhỏ nhất là Cà rốt: 22.000.

Đổi chỗ Cà rốt với Cà chua.

`[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Khoai tây 32000, Cà chua 25000]`

**Lượt 4:**

So sánh Khoai tây 32.000 với Cà chua 25.000.

Đổi chỗ hai mặt hàng.

`[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000]`

**Kết quả cuối cùng:**

1. Hành lá: 8.000 đồng/kg.
2. Cải ngọt: 18.000 đồng/kg.
3. Cà rốt: 22.000 đồng/kg.
4. Cà chua: 25.000 đồng/kg.
5. Khoai tây: 32.000 đồng/kg.

## 5. Độ phức tạp của Selection Sort

Với n mặt hàng:

- Lượt 1: n - 1 phép so sánh.
- Lượt 2: n - 2 phép so sánh.
- Các lượt tiếp theo giảm dần.
- Lượt cuối: 1 phép so sánh.

Tổng số phép so sánh:

`(n - 1) + (n - 2) + ... + 1`

`= n(n - 1)/2`

Độ phức tạp thời gian: O(n²).

Độ phức tạp bộ nhớ phụ: O(n) do phải tạo bản sao danh sách.

Với 2.000 mặt hàng:

`2000 × 1999 / 2 = 1.999.000 phép so sánh`.

Selection Sort vẫn thực hiện số phép so sánh như nhau dù danh sách đã xếp hoặc gần xếp xong, vì thuật toán vẫn phải tìm phần tử nhỏ nhất trong phần chưa sắp xếp.

## 6. Vì sao phải sao chép từng cặp [tên, giá]?

Nếu chỉ sao chép danh sách bên ngoài bằng cách sử dụng `items[:]`, các phần tử con vẫn là những đối tượng dùng chung với danh sách gốc.

Ví dụ:

- Danh sách gốc có mặt hàng Cà chua giá 25.000.
- Tạo danh sách sắp xếp bằng cách sao chép list ngoài.
- Sau đó đổi giá Cà chua thành 7.000 trong danh sách gốc.
- Danh sách đã lấy trước đó cũng có thể bị thay đổi giá theo.

Vì vậy, cần sao chép từng cặp `[tên, giá]` để tạo các list con độc lập.

Cách này giúp:

- Không thay đổi thứ tự nhập hàng.
- Không ảnh hưởng đến dữ liệu gốc khi sắp xếp.
- Không làm thay đổi bảng đã lấy khi cập nhật giá sau đó.

## 7. Kiểm thử chương trình

Các trường hợp cần kiểm tra:

| STT | Tình huống                     | Kết quả mong đợi          |
| --- | ------------------------------ | ------------------------- |
| 1   | Xem bảng giá                   | Giá tăng dần              |
| 2   | Thêm Bí đỏ giá 15.000          | Thêm thành công           |
| 3   | Thêm mặt hàng trùng tên        | Báo lỗi trùng             |
| 4   | Thêm giá 800                   | Báo lỗi giá               |
| 5   | Đổi giá Cà chua thành 7.000    | Đổi giá thành công        |
| 6   | Đổi giá mặt hàng không tồn tại | Báo lỗi                   |
| 7   | Xem 2 món rẻ nhất              | Hiển thị đúng 2 món       |
| 8   | Nhập k = 7                     | Báo lỗi số lượng          |
| 9   | Nhập menu = 9                  | Báo lựa chọn không hợp lệ |
| 10  | Chọn thoát                     | In số mặt hàng            |

Kiểm thử thêm:

- Ba mặt hàng cùng giá phải xếp theo tên.
- Danh sách rỗng phải trả về danh sách rỗng.
- Sắp xếp không làm thay đổi danh sách ban đầu.
- 2.000 mặt hàng phải hoàn thành trong thời gian quy định.

## 8. Kết luận

Chương trình sử dụng Selection Sort để sắp xếp bảng giá tăng dần, ưu tiên tên khi giá bằng nhau.

Việc sao chép từng cặp dữ liệu giúp bảo vệ danh sách nhập hàng ban đầu. Các chức năng thêm, đổi giá và xem món rẻ nhất được tách thành các hàm nghiệp vụ riêng.

Chương trình có xử lý dữ liệu không hợp lệ, giúp người dùng tiếp tục thao tác mà không làm dừng hệ thống.
