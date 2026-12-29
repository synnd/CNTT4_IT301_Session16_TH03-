"""Chương trình menu lịch suất chiếu Galaxy Cinema."""

from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    shows = make_shows()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:

            # Chức năng 1: Xem suất chiếu
            case "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")

                sub_choice = input("Xếp theo (1-2): ").strip()

                match sub_choice:
                    case "1":
                        mode = "gio"

                    case "2":
                        mode = "ghe"

                    case _:
                        print(
                            "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
                        )
                        continue

                result, rounds = sort_shows(shows, mode)

                for show in result:
                    code, film, time, seats = show

                    if seats == 0:
                        seat_text = "Hết vé"
                    else:
                        seat_text = f"{seats} ghế trống"

                    print(f"{code} | {time} | {film} | {seat_text}")

                print(f"(xếp xong sau {rounds} lượt)")

            # Chức năng 2: Thêm suất chiếu
            case "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")

                try:
                    new_code = add_show(
                        shows, code, film, time_text, seats_text
                    )

                    print(f"Đã thêm suất {new_code}")

                except ValueError as e:
                    print(f"Lỗi: {e}")

            # Chức năng 3: Đặt vé
            case "3":
                code = input("Mã suất: ")
                qty_text = input("Số vé: ")

                try:
                    remaining = book(shows, code, qty_text)

                    print(
                        f"Đặt vé thành công. Suất {code.strip().upper()} "
                        f"còn {remaining} ghế"
                    )

                except ValueError as e:
                    print(f"Lỗi: {e}")

            # Chức năng 4: Thoát
            case "4":
                print("Đã thoát chương trình.")
                break

            # Lựa chọn không hợp lệ
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1, 2, 3 hoặc 4.")


if __name__ == "__main__":
    main()