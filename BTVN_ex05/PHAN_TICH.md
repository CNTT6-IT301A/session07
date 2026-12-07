# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output và trường hợp biên

| Chức năng | Input | Output bình thường | Trường hợp biên / lỗi |
|---|---|---|---|
| Xem sao kê | k là số giao dịch cần xem | In mã, nội dung, tiền; mới nhất trước | k lớn hơn lịch sử thì in toàn bộ; lịch sử rỗng thì không có dòng giao dịch; k sai: `Số giao dịch phải là số nguyên dương` |
| Ghi giao dịch | Nội dung, số nguyên có dấu khác 0 | Thêm giao dịch mã tiếp theo và xác nhận | Nội dung trắng: `Nội dung không được để trống`; 0, `-0`, số thực, chữ hoặc chỉ dấu: `Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| Quan sát dung lượng | n từ 1 đến 100 | In kích thước list lúc đầu và mỗi lần cấp phát đổi | Sai n: `Số phần tử phải là số nguyên từ 1 đến 100`; các số byte phụ thuộc phiên bản/máy |
| Đo hiệu năng | Chọn chức năng 4 | So thời gian dựng sao kê cũ/mới ở 20.000, 40.000, 80.000 | Số đo có thể dao động theo máy; bản mới không sửa lịch sử |
| Thoát | Lựa chọn 5 | In lời cảm ơn | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Hàm nghiệp vụ không gọi `input()` hay `print()`. Các lỗi dữ liệu được báo bằng `ValueError`, CLI in lỗi rồi tiếp tục.

## 2. Luồng chương trình

Khởi tạo 5 giao dịch mẫu rồi lặp menu. Sao kê gọi `latest_first`, hàm giới hạn số dòng theo độ dài list và đọc chỉ số từ cuối về đầu. Ghi giao dịch kiểm tra nội dung và số tiền trước khi thêm. Chức năng dung lượng append từng phần tử 0 vào list rỗng và so `sys.getsizeof` sau mỗi lần thêm. Benchmark tạo riêng lịch sử giả lập cho mỗi kích thước rồi dùng `timeit` đo hai hàm.

## 3. `insert(0)` và đọc từ cuối

`statement_slow` thêm từng giao dịch vào đầu list. Khi chèn giao dịch thứ i (tính từ 1), i−1 phần tử cũ phải dịch phải; tổng số phần tử dịch là `0 + 1 + ... + (n−1) = n(n−1)/2`, nên thời gian O(n²). `latest_first` đọc n phần tử bằng chỉ số từ cuối, append vào list kết quả, nên O(n); không thay đổi list đầu vào.

Kết quả đo dưới đây được tạo bằng chức năng 4 của bài trên máy chạy hiện tại; số liệu được làm tròn đến mili giây. Tỉ lệ là xấp xỉ vì bộ hẹn giờ và tải máy có thể dao động.

| n | insert(0) (ms) | Đọc từ cuối (ms) | Tăng khi n gấp đôi: cũ / mới |
|---:|---:|---:|---|
| 20.000 | 160,88 | 2,12 | — |
| 40.000 | 714,51 | 2,14 | 4,44 lần / 1,01 lần |
| 80.000 | 2.874,49 | 6,73 | 4,02 lần / 3,15 lần |

Các tỉ lệ được tính từ các lần đo trên (40.000/20.000 và 80.000/40.000). Bản cũ tăng gần 4 lần, phù hợp với O(n²). Ở bản mới số tuyệt đối rất nhỏ nên thời gian hệ thống/độ nhiễu làm hai tỉ lệ khác 2; độ phức tạp vẫn O(n).

## 4. Mốc dung lượng list (n = 40)

Bảng dưới được sinh trực tiếp bởi `capacity_steps(40)` trên máy này; số byte không nên chép cố định sang Python/thiết bị khác.

| Số phần tử | `getsizeof` (byte) | Tăng thêm (byte) |
|---:|---:|---:|
| 0 | 56 | — |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

Python cấp phát thêm một lượng chỗ trống theo từng đợt để tránh xin vùng nhớ ở mọi lần `append`. Phần lớn lần thêm chỉ ghi vào chỗ còn sẵn; chỉ một số lần cần cấp vùng lớn hơn và chép phần tử. Vì vậy chi phí của `append` tính trung bình (amortized) là O(1), dù đôi lúc riêng một lần thêm tốn O(n).
