"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""
import re

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")
    match = re.fullmatch(r"([A-Za-z])([0-9]+)", text.strip())
    if match is None:
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(match.group(1).upper()) - ord("A")
    seat_number = int(match.group(2))
    if row_index >= len(hall) or seat_number < 1 or seat_number > len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row_index, seat_number - 1


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(ord('A') + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][seat_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_index, seat_index = parse_seat(hall, text)
    seat_name = f"{chr(ord('A') + row_index)}{seat_index + 1}"
    if hall[row_index][seat_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][seat_index] = "."
    return seat_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    total = sum(len(row) for row in hall)
    free = sum(seat == "." for row in hall for seat in row)
    return free, total


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if type(k) is not int or k < 1:
        return None
    for row_index, row in enumerate(hall):
        consecutive = 0
        for seat_index, seat in enumerate(row):
            if seat == ".":
                consecutive += 1
                if consecutive == k:
                    first = seat_index - k + 1
                    letter = chr(ord("A") + row_index)
                    return f"{letter}{first + 1}", f"{letter}{seat_index + 1}"
            else:
                consecutive = 0
    return None
