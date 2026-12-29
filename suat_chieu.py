"""Lịch suất chiếu Galaxy Cinema."""

import re


def make_shows():
    """Dữ liệu mẫu ban đầu."""
    return [ ["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5], ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42] ]


def check_time(text):
    """Kiểm tra giờ chiếu từ 08:00 đến 23:59."""
    cleaned = text.strip()

    if not re.fullmatch(r"\d{2}:\d{2}", cleaned):
        raise ValueError( "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59" )
    hour, minute = map(int, cleaned.split(":"))

    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError( "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59" )

    return cleaned


def find_show(shows, code):
    """Tìm suất chiếu theo mã, không phân biệt hoa thường."""
    clean_code = code.strip().upper()

    for show in shows:
        if show[0].upper() == clean_code:
            return show

    raise ValueError(f"Không có suất {clean_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất chiếu mới."""

    clean_code = code.strip().upper()

    # Kiểm tra mã suất
    if clean_code == "" or any( show[0].upper() == clean_code for show in shows ):
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    # Kiểm tra tên phim
    clean_film = film.strip()

    if clean_film == "":
        raise ValueError("Tên phim không được để trống")

    # Kiểm tra giờ chiếu
    clean_time = check_time(time_text)

    # Kiểm tra số ghế
    try:
        seats = int(seats_text.strip())

        if not re.fullmatch(r"[+-]?\d+", seats_text.strip()):
            raise ValueError

    except (ValueError, AttributeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])

    return clean_code


def sort_shows(shows, mode):
    """
    Bubble Sort có cờ dừng sớm.

    mode = "gio": Giờ tăng dần, cùng giờ thì mã tăng dần.
    mode = "ghe": Ghế giảm dần, cùng số ghế thì mã tăng dần.

    Trả về danh sách mới và số lượt sắp xếp.
    """

    # Tạo danh sách mới để không sửa lịch gốc
    result = [show[:] for show in shows]

    n = len(result)
    rounds = 0

    # Bubble Sort
    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):

            if mode == "gio":
                key1 = (result[j][2], result[j][0].upper())
                key2 = (result[j + 1][2], result[j + 1][0].upper())

                if key1 > key2:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

            elif mode == "ghe":
                key1 = (-result[j][3], result[j][0].upper())
                key2 = (-result[j + 1][3], result[j + 1][0].upper())

                if key1 > key2:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

        rounds += 1

        # Nếu không có hoán đổi thì danh sách đã được sắp xếp
        if not swapped:
            break

    return result, rounds


def book(shows, code, qty_text):
    """Đặt vé và trả về số ghế còn lại."""

    show = find_show(shows, code)

    # Kiểm tra số vé
    try:
        qty = int(qty_text.strip())

        if not re.fullmatch(r"[+-]?\d+", qty_text.strip()):
            raise ValueError

    except (ValueError, AttributeError):
        raise ValueError("Số vé phải từ 1 đến 10")

    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")

    # Kiểm tra số ghế còn lại
    if qty > show[3]:
        raise ValueError( f"Suất {show[0]} chỉ còn {show[3]} ghế" )

    # Chỉ cập nhật khi đặt vé hợp lệ
    show[3] -= qty

    return show[3]