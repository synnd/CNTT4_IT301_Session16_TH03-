# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

|  |  |  |  |
| - | - | - | - |

| Chức năng      | Dữ liệu nhập (kiểu)                                | Kết quả in ra khi hợp lệ                        | Thông báo trong các bẫy                                                                          |
| ---------------- | ------------------------------------------------------ | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Xem suất chiếu | Lựa chọn menu phụ                                   | Danh sách suất đã xếp và số lượt sắp xếp | `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`                                           |
| Thêm suất      | Mã (str), tên phim (str), giờ (str), số ghế (str) | `Đã thêm suất <mã>`                          | Mã trống/trùng, tên phim trống, giờ sai, số ghế không phải số nguyên hoặc ngoài 0–200 |
| Đặt vé        | Mã suất (str), số vé (str)                         | Đặt vé thành công và số ghế còn lại       | Không có suất, số vé ngoài 1–10, số vé vượt số ghế còn lại                            |
| Thoát           | Lựa chọn 4                                           | `Đã thoát chương trình.`                    | Không có                                                                                           |

## 2. Luồng chương trình (cả menu phụ)



- Khởi tạo danh sách 5 suất bằng make_shows().
- Hiển thị menu chính, dùng match case xử lý lựa chọn:
  - Case 1 – Xem suất: Hiện menu phụ. Chọn 1 thì xếp theo giờ tăng dần, chọn 2 thì xếp theo ghế giảm dần. Lựa chọn khác thì báo lỗi. In danh sách mới và số lượt.
  - Case 2 – Thêm suất: Nhập mã, tên phim, giờ, số ghế. Kiểm tra dữ liệu, hợp lệ thì thêm vào danh sách gốc.
  - Case 3 – Đặt vé: Nhập mã suất và số vé. Kiểm tra mã, số vé và ghế còn lại. Hợp lệ thì trừ số ghế.
  - Case 4 – Thoát: Kết thúc vòng lặp.
  - Case mặc định: Thông báo lựa chọn không hợp lệ.
- Lặp lại menu chính cho đến khi chọn thoát.

## 3. Hàm so sánh cho hai cách xếp



Sử dụng khóa so sánh kết hợp giữa khóa chính và mã suất để xử lý trường hợp bằng nhau.

| Chế độ           | Khóa so sánh               | Thứ tự                                            |
| ------------------- | ---------------------------- | --------------------------------------------------- |
| Theo giờ (`gio`) | `(giờ, mã.upper())`      | Giờ tăng dần, cùng giờ thì mã tăng dần     |
| Theo ghế (`ghe`) | `(-số_ghế, mã.upper())` | Ghế giảm dần, cùng số ghế thì mã tăng dần |

Ví dụ: S1 và S5 cùng có 42 ghế trống thì S1 đứng trước S5.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay



a. Giải thuật

1. Sao chép danh sách gốc sang danh sách mới để không làm thay đổi lịch ban đầu.
2. Duyệt các cặp phần tử liền kề.
3. Nếu sai thứ tự thì hoán đổi vị trí và bật cờ swapped = True.
4. Kết thúc mỗi lượt, tăng biến rounds.
5. Nếu không có hoán đổi (swapped = False) thì dừng sớm.
6. Trả về danh sách đã xếp và số lượt.


Chạy tay ví dụ

Trường hợp 1: Xếp theo giờ tăng dần.

Danh sách ban đầu:

S1(19:30) → S2(09:15) → S3(14:00) → S4(10:45) → S5(21:50)
Lượt				Danh sách sau khi xếp		Hoán đổi?
Ban đầu			S1 → S2 → S3 → S4 → S5
1				S2 → S3 → S4 → S1 → S5	Có
2				S2 → S4 → S3 → S1 → S5	Có
3				S2 → S4 → S3 → S1 → S5	Không
Kết quả: Dừng sau 3 lượt.

Trường hợp 2: Xếp theo ghế trống giảm dần.
Lượt				Danh sách sau khi xếp						Hoán đổi?
Ban đầu			S1(42) → S2(120) → S3(5) → S4(0) → S5(42)
1				S2(120) → S1(42) → S3(5) → S5(42) → S4(0)		Có
2				S2(120) → S1(42) → S5(42) → S3(5) → S4(0)		Có
3				S2(120) → S1(42) → S5(42) → S3(5) → S4(0)		Không
Kết quả: Dừng sau 3 lượt.

d. Độ phức tạp

- Trường hợp tốt nhất: \(O(n)\) – danh sách đã có thứ tự, dừng sau 1 lượt.
- Trường hợp trung bình và xấu nhất: \(O(n^2)\).
- Bộ nhớ phụ: \(O(n)\) do tạo danh sách mới để bảo toàn lịch gốc.
