# PHAN_TICH.md — Galaxy Showtimes CLI

## 1. Phân tích bài toán

Chương trình quản lý danh sách suất chiếu. Mỗi suất được biểu diễn bằng một list gồm 4 phần tử theo đúng thứ tự:

`[mã suất, tên phim, giờ chiếu, số ghế trống]`

Dữ liệu mẫu được tạo bởi `make_shows()` và giữ thứ tự nhập ban đầu. Khi xem theo giờ hoặc theo ghế, chương trình tạo một bản sao để sắp xếp; không sắp xếp trực tiếp danh sách gốc.

### Input/Output từng chức năng

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1.1 Xem theo giờ | Lựa chọn phụ `1` | In các suất theo giờ tăng dần; cùng giờ theo mã tăng dần; cuối danh sách in số lượt Bubble Sort | Lựa chọn phụ khác `1` hoặc `2`: in `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`; không thay đổi lịch gốc |
| 1.2 Xem theo ghế | Lựa chọn phụ `2` | In số ghế giảm dần; cùng số ghế theo mã tăng dần; 0 ghế in `Hết vé` | Mã cùng số ghế phải được sắp đúng thứ tự; không thay đổi lịch gốc |
| 2. Thêm suất | Mã, tên phim, giờ `HH:MM`, số ghế | Thêm một suất mới và in `Đã thêm suất <MÃ>` | Mã rỗng/trùng; tên phim rỗng; giờ sai định dạng hoặc ngoài 08:00–23:59; ghế không phải số nguyên hoặc ngoài 0–200 |
| 3. Đặt vé | Mã suất và số vé | Trừ số ghế tương ứng, in số ghế còn lại | Số vé không phải số nguyên 1–10; mã không tồn tại; số vé nhiều hơn số ghế còn lại. Khi lỗi, số ghế không đổi |
| 4. Thoát | Lựa chọn `4` | In `Tạm biệt!` và kết thúc | Lựa chọn menu chính khác `1`–`4`: báo không hợp lệ và tiếp tục menu |

### Quy tắc kiểm tra dữ liệu

- Mã suất được `strip()` và chuyển sang chữ hoa để so sánh không phân biệt hoa thường. Mã rỗng hoặc trùng đều bị từ chối.
- Tên phim được bỏ khoảng trắng hai đầu; chuỗi rỗng sau khi bỏ khoảng trắng bị từ chối.
- Giờ phải có đúng 5 ký tự, dấu `:` ở vị trí thứ ba, hai chữ số giờ và hai chữ số phút. Sau đó kiểm tra giờ từ 08 đến 23 và phút từ 00 đến 59.
- Số ghế phải là số nguyên từ 0 đến 200. Số vé phải là số nguyên từ 1 đến 10.
- Hàm nghiệp vụ chỉ nhận tham số và trả kết quả hoặc phát sinh `ValueError`; việc nhập/xuất thuộc `main.py`.

## 2. Thiết kế hàm và giải thuật

- `make_shows()`: tạo danh sách mẫu.
- `check_time(text)`: kiểm tra giờ và trả chuỗi giờ đã chuẩn hóa.
- `find_show(shows, code)`: tìm suất theo mã, không phân biệt hoa thường.
- `add_show(...)`: kiểm tra dữ liệu và chỉ thêm sau khi tất cả hợp lệ.
- `_comes_before(show_a, show_b, mode)`: quyết định suất A có đứng trước B không.
- `sort_shows(shows, mode)`: sao chép danh sách, dùng Bubble Sort có cờ dừng sớm và trả về danh sách mới cùng số lượt.
- `book(shows, code, qty_text)`: kiểm tra số vé, mã suất và ghế còn lại rồi mới cập nhật.

### Quy tắc so sánh

Với `mode = "gio"`, giờ tăng dần; nếu cùng giờ thì mã suất tăng dần.

Với `mode = "ghe"`, số ghế trống giảm dần; nếu cùng số ghế thì mã suất tăng dần. Vì vậy S1 đứng trước S5 khi cả hai cùng 42 ghế.

### Bubble Sort có cờ dừng sớm

1. Tạo bản sao danh sách đầu vào.
2. Mỗi lượt đặt `swapped = False`.
3. Duyệt các cặp kề nhau. Nếu phần tử trái không đứng trước phần tử phải thì đổi chỗ và đặt `swapped = True`.
4. Kết thúc lượt, nếu `swapped` vẫn là `False`, danh sách đã đúng thứ tự và thuật toán dừng sớm.
5. Trả về bản sao đã xếp và số lượt thật sự đã chạy.

```text
BẮT ĐẦU
   |
   v
Sao chép danh sách; lượt = 0
   |
   v
Danh sách có ít nhất 2 phần tử?
   | Không -> Trả bản sao và lượt
   | Có
   v
Bắt đầu lượt; swapped = False; lượt = lượt + 1
   |
   v
Duyệt từng cặp kề nhau
   |
   v
Trái đã đứng trước phải?
   | Có -> Giữ nguyên, xét cặp tiếp theo
   | Không
   v
Đổi chỗ; swapped = True
   |
   v
Đã hết các cặp trong lượt?
   | Không -> Xét cặp tiếp theo
   | Có
   v
swapped == False?
   | Có -> Trả bản sao và lượt
   | Không -> Bắt đầu lượt tiếp theo
```

**Ý nghĩa cờ:** `swapped` ghi nhận trong lượt hiện tại có đổi chỗ hay không. Nếu cả lượt không đổi chỗ, mọi cặp kề nhau đều đã đúng thứ tự nên có thể kết thúc.

## 3. Chạy tay Bubble Sort theo giờ trên 5 suất mẫu

Thứ tự ban đầu: `[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]`.

| Lượt | Danh sách sau lượt | Cờ | Giải thích |
|---|---|---|---|
| Ban đầu | S1, S2, S3, S4, S5 | — | Theo thứ tự nhập |
| 1 | S2, S3, S4, S1, S5 | True | S1 lần lượt đổi với S2, S3 và S4 |
| 2 | S2, S4, S3, S1, S5 | True | S3 (14:00) đổi với S4 (10:45) |
| 3 | S2, S4, S3, S1, S5 | False | Không có cặp nào cần đổi; thuật toán dừng |

Lượt 3 xác nhận toàn bộ danh sách đã có thứ tự. Vì lượt này không đổi chỗ nên kết quả là **3 lượt**. Nếu danh sách đã xếp sẵn, thuật toán cần 1 lượt xác nhận. Nếu chỉ có một cặp kề nhau bị đảo, cần 1 lượt sửa và 1 lượt xác nhận, tổng cộng 2 lượt.

## 4. Luồng chương trình tổng quát

```text
Khởi tạo danh sách bằng make_shows()
Lặp menu chính:
    Nhập lựa chọn
    Nếu 1:
        Nhập kiểu xếp
        Nếu kiểu không hợp lệ: báo lỗi, quay lại menu
        Gọi sort_shows(), in danh sách và số lượt
    Nếu 2:
        Nhập mã, tên phim, giờ, số ghế
        Gọi add_show(); báo thành công hoặc ValueError
    Nếu 3:
        Nhập mã suất và số vé
        Gọi book(); báo thành công hoặc ValueError
    Nếu 4:
        In lời chào và thoát
    Trường hợp khác:
        Báo lựa chọn không hợp lệ
```

## 5. Cách chạy và tự kiểm tra

```bash
python kiem_tra.py
python main.py
```

Bài đạt yêu cầu khi cả 4 mục kiểm tra đều hiển thị `ĐẠT` và kết quả là `4/4 mục đạt`.
