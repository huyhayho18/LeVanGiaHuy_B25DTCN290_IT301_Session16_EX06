# Phân tích và thiết kế: hàng chờ pha chế

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không nhập thêm (`choice = "1"`) | Danh sách `1. HH:MM | CHxxx | Món` theo `(giờ, mã)` | Trống: `Không có đơn chờ`; không sửa `orders` |
| 2. Nhận đơn | `code: str`, `time_text: str`, `drink: str` | `Đã nhận CHxxx` | Mã sai: `Lỗi: Mã đơn phải có dạng CH và 3 chữ số`; trùng: `Lỗi: Mã đơn đã có: <mã>`; giờ sai: `Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00`; món trống: `Lỗi: Tên món không được để trống` |
| 3. Pha xong đơn sớm nhất | Không nhập thêm (`choice = "3"`) | `Mời nhận <mã>: <món> (đặt lúc <giờ>)` | Trống: `Lỗi: Không có đơn chờ` |
| 4. Đo hai cách xếp | Không nhập thêm (`n = 1000, 2000, 4000`) | Bảng `n | Insertion (ms) | Selection (ms) | bản chép (byte)` | Trên hàng gần xếp xong, Insertion nhanh hơn Selection nhiều lần; Selection tăng gần 4 lần khi `n` gấp đôi |
| 5. Thoát | Không nhập thêm (`choice = "5"`) | `Còn <m> đơn chờ. Tạm biệt!` | Sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Khởi tạo `orders = make_orders()`, lặp menu 1–5: chọn 1 gọi `insertion_view(orders)` in danh sách; chọn 2 gọi `add_order(...)` bắt `ValueError`; chọn 3 gọi `serve(orders)` bắt `ValueError`; chọn 4 gọi `bench(n)` với `1000, 2000, 4000` và in bảng; chọn 5 in số đơn còn lại rồi thoát; chọn khác in báo lỗi lựa chọn.

## 3. Số phép so sánh trên hàng gần xếp

- **Insertion sort:** gần `O(n)` khi chỉ có vài đơn lệch (mỗi phần tử đúng chỗ chỉ so sánh 1 lần, chỉ các đơn lệch mới dịch chuyển).
- **Selection sort:** luôn `n*(n-1)/2` phép so sánh (`O(n^2)`) bất kể hàng đã gần xếp hay chưa, nên khi `n` gấp đôi thời gian tăng gần 4 lần.

## 4. Bảng số đo trên máy của bạn

| n | Insertion (ms) | Selection (ms) | bản chép (byte) |
|---|---|---|---|
| 1000 | 0.9 | 55.7 | 8056
| 2000 | 1.7 | 240.9 | 16056
| 4000 | 3.5 | 900.0 | 32056

Phiên bản Python, máy đo: Python 3.14

## 5. Bộ nhớ phụ

Cột `bản chép (byte)` tăng tuyến tính `O(n)` theo `n` (xấp xỉ 8 byte/con trỏ tham chiếu trên kiến trúc 64-bit). Nên xếp **tại chỗ** khi không cần giữ nguyên thứ tự gốc của `orders` hoặc khi bộ nhớ hạn chế; nên xếp trên **bản chép** khi cần bảo toàn thứ tự nhận đơn ban đầu cho các thao tác xem/đo.