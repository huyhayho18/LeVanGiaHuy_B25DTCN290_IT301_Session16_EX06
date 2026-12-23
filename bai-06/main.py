"""Chương trình menu dòng lệnh hàng chờ pha chế The Coffee House. Chạy: python main.py"""
from hang_cho_pha import make_orders, add_order, insertion_view, serve, bench


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====")
    print("1. Xem hàng chờ")
    print("2. Nhận đơn")
    print("3. Pha xong đơn sớm nhất")
    print("4. Đo hai cách xếp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                ordered = insertion_view(orders)
                if not ordered:
                    print("Không có đơn chờ")
                else:
                    for idx, (code, time_text, drink) in enumerate(ordered, start=1):
                        print(f"{idx}. {time_text} | {code} | {drink}")
            case "2":
                code = input("Mã đơn: ")
                time_text = input("Giờ đặt (HH:MM): ")
                drink = input("Món: ")
                try:
                    norm_code = add_order(orders, code, time_text, drink)
                    print(f"Đã nhận {norm_code}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "3":
                try:
                    code, time_text, drink = serve(orders)
                    print(f"Mời nhận {code}: {drink} (đặt lúc {time_text})")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "4":
                print("n | Insertion (ms) | Selection (ms) | bản chép (byte)")
                for n in (1000, 2000, 4000):
                    _, ms_ins, ms_sel, copy_bytes = bench(n)
                    print(f"{n} | {ms_ins:.1f} | {ms_sel:.1f} | {copy_bytes}")
            case "5":
                print(f"Còn {len(orders)} đơn chờ. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()