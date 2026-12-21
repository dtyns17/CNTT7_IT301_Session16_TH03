"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Kiểm tra và trả giờ đã chuẩn hóa theo HH:MM trong khoảng 08:00-23:59."""
    time_text = str(text).strip()
    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if (len(time_text) != 5 or time_text[2] != ":"
            or not time_text[:2].isdigit() or not time_text[3:].isdigit()):
        raise ValueError(message)
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError(message)
    return time_text


def find_show(shows, code):
    """Tìm suất theo mã không phân biệt hoa thường; không có thì ValueError."""
    normalized_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == normalized_code:
            return show
    raise ValueError(f"Không có suất {normalized_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất mới sau khi kiểm tra toàn bộ dữ liệu; trả về mã chuẩn hóa."""
    normalized_code = str(code).strip().upper()
    if not normalized_code or any(show[0].upper() == normalized_code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {normalized_code}")
    normalized_film = str(film).strip()
    if not normalized_film:
        raise ValueError("Tên phim không được để trống")
    normalized_time = check_time(time_text)
    try:
        seats_text = str(seats_text).strip()
        if not seats_text or not seats_text.isdecimal():
            raise ValueError
        seats = int(seats_text)
    except (TypeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([normalized_code, normalized_film, normalized_time, seats])
    return normalized_code


def _comes_before(show_a, show_b, mode):
    """Trả True nếu suất a phải đứng trước suất b theo chế độ được chọn."""
    code_a = show_a[0].upper()
    code_b = show_b[0].upper()
    if mode == "gio":
        key_a, key_b = show_a[2], show_b[2]
        if key_a != key_b:
            return key_a < key_b
    elif mode == "ghe":
        key_a, key_b = show_a[3], show_b[3]
        if key_a != key_b:
            return key_a > key_b
    else:
        raise ValueError('mode phải là "gio" hoặc "ghe"')
    return code_a < code_b


def sort_shows(shows, mode):
    """Trả bản sao đã xếp bằng Bubble Sort có cờ và số lượt đã thực hiện."""
    result = [show.copy() for show in shows]
    pass_count = 0
    if not result:
        return result, pass_count
    for end in range(len(result) - 1, 0, -1):
        pass_count += 1
        swapped = False
        for index in range(end):
            if not _comes_before(result[index], result[index + 1], mode):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result, pass_count


def book(shows, code, qty_text):
    """Đặt từ 1 đến 10 vé; chỉ trừ ghế khi mã và số lượng đều hợp lệ."""
    try:
        qty_text = str(qty_text).strip()
        if not qty_text or not qty_text.isdecimal():
            raise ValueError
        quantity = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if not 1 <= quantity <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= quantity
    return show[3]
