## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem danh sách | Danh sách đơn hàng | In danh sách đơn và tổng tiền thu hộ |
| 2. Thêm đơn | Mã đơn, người nhận, quận, tiền thu hộ | Thêm đơn và thông báo kết quả |
| 3. Tra cứu | Mã đơn cần tìm | In đơn tìm thấy hoặc không tìm thấy, kèm số lần so sánh |
| 4. Đếm theo quận | Tên quận | In số đơn thuộc quận |
| 5. Thoát | Lựa chọn 5 | In lời chào và kết thúc chương trình |

### Xử lý dữ liệu sai

- Mã đơn được chuyển thành chữ in hoa và bỏ khoảng trắng hai đầu.
- Mã trống, mã trùng, người nhận trống, quận trống hoặc tiền thu hộ không phải số nguyên không âm: báo lỗi ValueError.
- Khi thêm đơn lỗi, danh sách không bị thay đổi.
- Tra cứu không phân biệt chữ hoa và chữ thường.
- Menu nhập sai (abc, 7, 2.5 hoặc Enter) sẽ thông báo lỗi và yêu cầu nhập lại.

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn bằng make_orders().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu nhập sai hoặc có lỗi, thông báo và quay lại menu.
6. Nếu chọn 5, in lời chào và kết thúc.

## 3. Số lần so sánh khi tra cứu

Với 5 đơn mẫu:

| Trường hợp | Mã đơn | Số lần so sánh |
|---|---|---|
| Mã ở đầu | GH1001 | 1 |
| Mã ở cuối | GH1005 | 5 |
| Mã không tồn tại | GH9999 | 5 |

Với n đơn:
- Tốt nhất: 1 bước.
- Xấu nhất: n bước.

## 4. Độ phức tạp Big-O

| Chức năng | Big-O | Giải thích |
|---|---|---|
| 1. Xem danh sách và tính tổng | O(n) | Duyệt toàn bộ danh sách |
| 2. Thêm đơn | O(n) | Kiểm tra mã trùng phải duyệt danh sách |
| 3. Tra cứu đơn | O(n) | Tìm kiếm tuyến tính |
| 4. Đếm theo quận | O(n) | Duyệt toàn bộ danh sách để đếm |

Chức năng thoát có độ phức tạp O(1).
