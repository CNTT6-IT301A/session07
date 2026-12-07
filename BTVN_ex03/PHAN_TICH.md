# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output và trường hợp biên

| Chức năng | Input | Output bình thường | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem danh sách | Không | Mỗi đơn có số thứ tự, mã, trạng thái, tiền; cuối in tổng | Rỗng: `Chưa có đơn nào.` và `Tổng: 0 đơn` |
| Nhận đơn | Mã `PC` + 4 chữ số, số tiền dương nguyên | Thêm `[mã, "MOI", tiền]` vào cuối | Mã sai: `Mã đơn phải có dạng PC và 4 chữ số`; tiền không dương/nguyên: `Số tiền phải là số nguyên dương` |
| Hủy đơn | Mã đơn | Chuyển mọi đơn trùng mã đang `MOI` sang `HUY`; báo số đơn | Không có đơn đang chờ: `Không có đơn <MÃ> đang chờ`; mã sai dạng báo lỗi định dạng |
| Bỏ đơn hủy | Chọn thao tác 1 ở menu dọn | Bỏ mọi `HUY`, giữ nguyên thứ tự `MOI` | Không có đơn hủy thì bỏ 0 |
| Gộp trùng liền nhau | Chọn thao tác 2 | Giữ đơn đầu của mỗi nhóm mã liên tiếp | `A, B, A` giữ cả ba; danh sách rỗng/một đơn không lỗi |
| Đảo danh sách | Chọn thao tác 3 | Đảo thứ tự tại chỗ | Rỗng/một đơn vẫn hợp lệ |
| Menu | Lựa chọn 1–5 hoặc thao tác phụ 1–3 | Chạy chức năng đã chọn | Sai lựa chọn menu phụ: `Lựa chọn không hợp lệ.`; sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ không nhập/in. Danh sách được sửa tại chỗ để các tham chiếu đến list vẫn trỏ đúng dữ liệu.

## 2. Luồng chương trình

Khởi tạo bản sao 9 đơn mẫu rồi lặp menu chính. Các thao tác thêm/hủy/dọn được gọi trên cùng list; nếu hàm báo `ValueError`, CLI in `Lỗi: ...` và trở lại menu. Khi dọn, `compact` đi từ trái sang phải, đổi chỗ từng đơn `MOI` với vị trí trống tiếp theo, do đó giữ nguyên thứ tự tương đối của các đơn đang chờ.

## 3. Chạy tay `compact` trên danh sách mẫu

Danh sách đầu vào theo chỉ số: `0:1001(MOI), 1:1002(HUY), 2:1003(MOI), 3:1003(MOI), 4:1004(HUY), 5–7:1005(MOI), 8:1006(MOI)`. Bảng ghi mã rút gọn PC1001 thành 1001. Hai phép gán khi đổi chỗ được tính là hai lần gán phần tử vào list.

| Chỉ số đọc | Chỉ số ghi trước bước | Thao tác | Mã sau bước | Gán tích lũy |
|---:|---:|---|---|---:|
| 0 | 0 | Giữ tại chỗ | 1001,1002,1003,1003,1004,1005,1005,1005,1006 | 0 |
| 1 | 1 | Bỏ qua HUY | như trên | 0 |
| 2 | 1 | Đổi chỗ | 1001,1003,1002,1003,1004,1005,1005,1005,1006 | 2 |
| 3 | 2 | Đổi chỗ | 1001,1003,1003,1002,1004,1005,1005,1005,1006 | 4 |
| 4 | 3 | Bỏ qua HUY | như trên | 4 |
| 5 | 3 | Đổi chỗ | 1001,1003,1003,1005,1004,1002,1005,1005,1006 | 6 |
| 6 | 4 | Đổi chỗ | 1001,1003,1003,1005,1005,1002,1004,1005,1006 | 8 |
| 7 | 5 | Đổi chỗ | 1001,1003,1003,1005,1005,1005,1004,1002,1006 | 10 |
| 8 | 6 | Đổi chỗ | 1001,1003,1003,1005,1005,1005,1006,1002,1004 | 12 |

Kết thúc có 7 đơn `MOI` ở đầu, hai đơn `HUY` ở cuối và 12 phép gán phần tử vào list.

## 4. Bỏ đơn hủy: `remove` so với dồn tại chỗ

Với n đơn và x đơn hủy, xóa từng đơn ở giữa bằng `remove`/`del` có thể dịch phần tử phía sau mỗi lần; trường hợp x gần n/2 cho tổng dịch bậc O(n²). Dồn bằng hai chỉ số đọc/ghi chỉ duyệt list một lần, tối đa O(n) phép xử lý và O(1) bộ nhớ phụ. `del orders[write_index:]` chỉ cắt phần đuôi liên tục đúng một lần sau lượt dồn, không gây chuỗi dịch lặp lại nên vẫn O(n) tổng thể.

Với 200.000 đơn xen kẽ `MOI`/`HUY`, cách dồn giữ 100.000 đơn; hàm chạy trong giới hạn kiểm tra 2 giây.
