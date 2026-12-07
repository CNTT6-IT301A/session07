"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        if choice == "1":
            try:
                count_text = input("Số giao dịch: ").strip()
                if not count_text.isdecimal() or int(count_text) < 1:
                    raise ValueError("Số giao dịch phải là số nguyên dương")
                for code, content, amount in latest_first(txs, int(count_text)):
                    print(f"{code} | {content} | {money(amount)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            try:
                content = input("Nội dung: ")
                amount = input("Số tiền (âm là tiền ra): ")
                tx = add_tx(txs, content, amount)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                count_text = input("Số phần tử (1-100): ").strip()
                if not count_text.isdecimal() or not 1 <= int(count_text) <= 100:
                    raise ValueError("Số phần tử phải là số nguyên từ 1 đến 100")
                print("số phần tử | getsizeof (byte)")
                for count, size in capacity_steps(int(count_text)):
                    print(f"{count} | {size}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for size, slow_ms, latest_ms in benchmark(SIZES, number=1):
                print(f"{size} | {slow_ms:.1f} | {latest_ms:.2f}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
