"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def _parse_positive_int(text):
    raw = text.strip()
    if not raw or raw.startswith(("+", "-")) or not raw.isdigit():
        raise ValueError("Số phiên phải là số nguyên dương")
    val = int(raw)
    if val <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    return val


def _add_price_menu(prices):
    raw_price = input("Giá đóng cửa (đồng): ")
    try:
        session_count = add_price(prices, raw_price)
    except ValueError as err:
        print(f"Lỗi: {err}")
    else:
        print(f"Đã thêm phiên {session_count}.")


def _recent_menu(prices):
    raw_k = input("Số phiên: ")
    try:
        k = _parse_positive_int(raw_k)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    recent_list, avg_val = recent_average(prices, k)
    if not recent_list or avg_val is None:
        print("Chưa có dữ liệu phiên nào.")
        return

    formatted_prices = ", ".join(money(p) for p in recent_list)
    print(formatted_prices)
    print(f"Trung bình {len(recent_list)} phiên: {money(avg_val)}")


def _best_trade_menu(prices):
    trade = best_trade(prices)
    if trade is None:
        print("Không có cách mua bán nào có lãi.")
    else:
        buy_s, sell_s, profit_val = trade
        print(f"Mua phiên {buy_s}, bán phiên {sell_s}: lãi {money(profit_val)} mỗi cổ phiếu.")


def _benchmark_menu():
    rows = benchmark(SIZES, number=5)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for n, ms_val, byte_size in rows:
        if prev_ms is not None and prev_ms > 0:
            ratio = ms_val / prev_ms
            print(f"{n} | {ms_val:.2f} (x{ratio:.1f}) | {byte_size}")
        else:
            print(f"{n} | {ms_val:.2f} | {byte_size}")
        prev_ms = ms_val


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _add_price_menu(prices)
        elif choice == "2":
            _recent_menu(prices)
        elif choice == "3":
            _best_trade_menu(prices)
        elif choice == "4":
            _benchmark_menu()
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()