## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (`add_price`) | Chuỗi giá `text` (`str`) | Thêm vào cuối `prices`, trả về số phiên (`int`) và in `Đã thêm phiên <n>.` | Ngoài `1.000..10.000.000`, số âm, số thực, chữ hoặc rỗng: `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| 2 (`recent_average`) | Số phiên `k` (`str` ở CLI -> `int`) | In danh sách giá cách nhau dấu phẩy và `Trung bình <m> phiên: <giá>` (làm tròn xuống) | `k <= 0` hoặc không phải số nguyên dương: `Lỗi: Số phiên phải là số nguyên dương`<br>`k` lớn hơn số phiên: lấy tất cả các phiên hiện có<br>Danh sách rỗng: `([], None)` / chưa có dữ liệu |
| 3 (`best_trade`) | `prices` (`list[int]`) | `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.` | Giá giảm dần, rỗng hoặc 1 phiên: `None` -> `Không có cách mua bán nào có lãi.`<br>Cùng lãi: ưu tiên phiên bán sớm nhất (`idx` nhỏ nhất), rồi phiên mua sớm nhất (`min_idx` nhỏ nhất) |
| 4 (`benchmark`) | `SIZES = (50000, 100000, 200000)` | Bảng `n \| best_trade (ms) \| getsizeof list giá (byte)` | 500.000 phiên hoàn thành `< 1s` trong một lượt duyệt $O(n)$, không gian phụ $O(1)$ |
| 5 / Menu chính | Lựa chọn `1-5` (`str`) | Chọn `5` in `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `prices = make_prices()` (10 phiên mẫu của FPT), lặp in menu chính và đọc lựa chọn `1-5`.
2. Chọn `1`: gọi `add_price(prices, raw_price)`; nếu hợp lệ in `Đã thêm phiên <n>.`, nếu `ValueError` in `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000`.
3. Chọn `2`: kiểm tra `k` là số nguyên dương; gọi `recent_average(prices, k)`, in các mức giá định dạng `money()` và giá trung bình làm tròn xuống (`//`).
4. Chọn `3`: gọi `best_trade(prices)`; in phiên mua, phiên bán và lãi mỗi cổ phiếu, hoặc `Không có cách mua bán nào có lãi.` nếu trả về `None`.
5. Chọn `4`: chạy `benchmark((50000, 100000, 200000))` và in bảng thời gian + `sys.getsizeof`.
6. Chọn `5`: in lời lưu ý và thoát; nhập sai ở menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n - 1)}{2}$ | Thời gian $O(n^2)$, bộ nhớ phụ $O(1)$ | Khoảng $1.25 \times 10^{11}$ phép tính (~hàng chục đến hàng trăm giây, vượt xa 1s) |
| Một lượt | $n - 1$ | Thời gian $O(n)$, bộ nhớ phụ $O(1)$ | Khoảng $499.999$ bước (~15–40 ms, hoàn thành dễ dàng trong `< 1s`) |

Chạy tay `best_trade` trên 10 phiên mẫu `[97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | `97.500` | Phiên 1 (`97.500`) | Không có (`None`) |
| 2 | `98.200` | Phiên 1 (`97.500`) | Mua 1, bán 2: `700` |
| 3 | `96.800` | Phiên 3 (`96.800`) | Mua 1, bán 2: `700` |
| 4 | `95.400` | Phiên 4 (`95.400`) | Mua 1, bán 2: `700` |
| 5 | `99.100` | Phiên 4 (`95.400`) | Mua 4, bán 5: `3.700` |
| 6 | `101.300` | Phiên 4 (`95.400`) | Mua 4, bán 6: `5.900` |
| 7 | `100.200` | Phiên 4 (`95.400`) | Mua 4, bán 6: `5.900` |
| 8 | `102.800` | Phiên 4 (`95.400`) | Mua 4, bán 8: `7.400` |
| 9 | `101.900` | Phiên 4 (`95.400`) | Mua 4, bán 8: `7.400` |
| 10 | `103.500` | Phiên 4 (`95.400`) | Mua 4, bán 10: `8.100` |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: *(điền phiên bản Python và cấu hình máy đo của bạn)*

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | *(điền số đo)* | *(điền số đo)* |
| 100.000 | *(điền số đo)* | *(điền số đo)* |
| 200.000 | *(điền số đo)* | *(điền số đo)* |

- **Khi `n` gấp đôi:** Thời gian chạy `best_trade` tăng khoảng `~2.0x` (tuyến tính theo `n`), và `sys.getsizeof` của list cũng tăng khoảng `~2x` khi cấp phát thêm con trỏ phần tử trong mảng động.
- **`sys.getsizeof` của list có tính bộ nhớ của các số bên trong không?** Không: `sys.getsizeof(prices)` chỉ đo kích thước bản thân đối tượng `list` (phần header và mảng các con trỏ 8-byte tham chiếu tới từng đối tượng `int`), không cộng dồn kích thước các đối tượng `int` riêng lẻ nằm trên heap.