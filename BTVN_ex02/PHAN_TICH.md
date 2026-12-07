# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output và trường hợp biên

| Chức năng | Input | Output bình thường | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem sơ đồ | Không | In từng hàng và số ghế trống/tổng số ghế | Sơ đồ khởi đầu có 44/50 ghế trống |
| Đặt ghế | Tên ghế, ví dụ `a5` | Đổi ô thành `X`; in `Đã đặt ghế A5.` | Sai mẫu: `Ghế không hợp lệ`; ngoài phòng: `Ghế ngoài phòng chiếu`; ghế đã đặt: `Ghế A5 đã có người đặt` |
| Hủy ghế | Tên ghế | Đổi `X` thành `.`; in `Đã hủy ghế C5.` | Sai mẫu/ngoài phòng như trên; ghế trống: `Ghế C5 chưa được đặt` |
| Tìm khối liền nhau | Số người k từ 1 đến 10 | Gợi ý khối trống đầu tiên, xét hàng và ghế tăng dần | Sai k: `Số người phải là số nguyên từ 1 đến 10`; không có khối: `Không còn đủ ghế liền nhau.`; k bằng cả hàng và khối cuối hàng đều được xét |
| Thoát | Lựa chọn 5 | In lời chào và kết thúc | Lựa chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Kích thước phòng khi gọi `make_hall` phải là số nguyên với 1–26 hàng và 1–30 ghế/hàng; nếu sai hàm báo `Kích thước phòng không hợp lệ`. Hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả/`ValueError`; việc nhập và in thuộc `main.py`.

## 2. Luồng chương trình

1. Tạo phòng 5 × 10, sau đó đặt các ghế mẫu.
2. Lặp menu đến khi chọn thoát. Với lựa chọn 2–4, đọc dữ liệu, gọi hàm nghiệp vụ và báo lỗi nếu dữ liệu không hợp lệ; lỗi không làm dừng menu.
3. Tìm khối: với từng hàng, đếm liên tiếp các ô `.`; gặp `X` thì đặt lại bộ đếm. Khi bộ đếm bằng k, trả về ghế đầu và ghế cuối.

## 3. Sơ đồ tham chiếu và `is`

Với cách tạo sai `[["."] * 3] * 2`, phép nhân list bên ngoài sao chép tham chiếu hàng:

```text
hall ──> [ ──┬──> [".", ".", "."]
             └──> [".", ".", "."]  (cùng một list)
```

Do đó `hall[0] is hall[1]` là `True`, và đặt một ghế sẽ làm đổi cả hai hàng. Cách dùng trong bài là `[["."] * cols for _ in range(rows)]`:

```text
hall ──> [ ──> [".", ".", "."]
          └──> [".", ".", "."]  (hai list riêng)
```

Khi đó `hall[0] is hall[1]` là `False`. `make_hall` tạo một list mới cho mỗi hàng.

## 4. Đổi tên ghế và độ phức tạp

Tên hàng A bắt đầu tại chỉ số 0; `C5` thành `(ord("C") - ord("A"), 5 - 1)`, tức `(2, 4)`. Chữ thường được đổi sang chữ hoa trước khi tính.

| Thao tác | Big-O theo R hàng, C ghế/hàng | Giải thích |
|---|---:|---|
| Tạo phòng | O(R × C) | Khởi tạo từng ô |
| Đọc/đặt/hủy một ghế | O(1) | Chuyển tên ghế và truy cập trực tiếp theo hai chỉ số |
| Đếm ghế trống | O(R × C) | Kiểm tra từng ô |
| Tìm khối k ghế | O(R × C) | Mỗi hàng được duyệt tối đa một lần |
