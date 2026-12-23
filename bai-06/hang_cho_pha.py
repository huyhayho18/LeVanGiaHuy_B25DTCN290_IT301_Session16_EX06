"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import random
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    """Giờ HH:MM từ 07:00 đến 22:00; trả chuỗi đã bỏ khoảng trắng."""
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hh, mm = cleaned[:2], cleaned[3:]
    if not (hh.isdigit() and mm.isdigit()):
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hour, minute = int(hh), int(mm)
    if not (0 <= minute <= 59):
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    if hour < 7 or hour > 22 or (hour == 22 and minute > 0):
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    return cleaned


def _order_key(order):
    """Khóa so sánh: giờ đặt tăng dần, cùng giờ thì mã đơn nhỏ hơn trước."""
    return (order[1], order[0])


def add_order(orders, code, time_text, drink):
    """Nhận đơn mới vào cuối; mã CH + 3 chữ số, không trùng; trả mã."""
    norm_code = code.strip().upper()
    if not (len(norm_code) == 5 and norm_code.startswith("CH") and norm_code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    for existing_code, _, _ in orders:
        if existing_code == norm_code:
            raise ValueError(f"Mã đơn đã có: {norm_code}")
    norm_time = check_time(time_text)
    norm_drink = drink.strip()
    if not norm_drink:
        raise ValueError("Tên món không được để trống")
    orders.append((norm_code, norm_time, norm_drink))
    return norm_code


def insertion_view(orders):
    """List MỚI theo giờ đặt tăng dần, cùng giờ theo mã; Insertion sort; không sửa orders."""
    # Ý tưởng: sao chép orders rồi chèn từng đơn vào đúng vị trí theo (giờ đặt, mã đơn).
    # Độ phức tạp: O(n) tốt nhất (gần xếp), O(n^2) xấu nhất; bộ nhớ phụ O(n).
    arr = list(orders)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and _order_key(arr[j]) > _order_key(key):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def selection_view(orders):
    """Cùng kết quả với insertion_view nhưng bằng Selection sort (để đo so sánh)."""
    # Ý tưởng: sao chép orders rồi lặp chọn phần tử nhỏ nhất ở đoạn chưa xếp.
    # Độ phức tạp: O(n^2) mọi trường hợp; bộ nhớ phụ O(n).
    arr = list(orders)
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if _order_key(arr[j]) < _order_key(arr[min_idx]):
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def serve(orders):
    """Lấy ra đơn sớm nhất (theo insertion_view) khỏi hàng chờ; trả đơn đó."""
    if not orders:
        raise ValueError("Không có đơn chờ")
    ordered = insertion_view(orders)
    earliest = ordered[0]
    orders.remove(earliest)
    return earliest


def bench(size):
    """(size, ms Insertion, ms Selection, số byte của list chép) trên hàng chờ gần xếp xong: đã xếp rồi chen 5 đơn muộn ở đầu."""
    base = [(f"CH{i:03d}" if i < 1000 else f"CH{i}", f"{7 + (i // 60) % 15:02d}:{i % 60:02d}", "Món") for i in range(size)]
    ordered = insertion_view(base)
    late = [(f"CH{9000 + k}", "21:59", "Late") for k in range(5)]
    nearly = late + ordered[:-5]

    ms_ins = timeit.timeit(lambda: insertion_view(nearly), number=1) * 1000.0
    ms_sel = timeit.timeit(lambda: selection_view(nearly), number=1) * 1000.0
    copy_bytes = sys.getsizeof(list(nearly))
    return (size, ms_ins, ms_sel, copy_bytes)