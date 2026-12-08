"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    raw_text = text.strip()
    if not raw_text or raw_text.startswith(("+", "-")):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    if not raw_text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    price_value = int(raw_text)
    if not 1000 <= price_value <= 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    prices.append(price_value)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices:
        return [], None

    take_count = min(k, len(prices))
    recent_slice = prices[-take_count:] if take_count > 0 else []
    if not recent_slice:
        return [], None

    avg_floor = sum(recent_slice) // len(recent_slice)
    return recent_slice[:], avg_floor


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    # Duyệt một lượt O(n) với không gian phụ O(1): giữ chỉ số giá thấp nhất đến hiện tại
    # Chỉ cập nhật lãi tốt nhất khi profit > best_profit (strict >) để ưu tiên phiên bán sớm nhất,
    # rồi phiên mua sớm nhất (do chỉ cập nhật min_idx khi price < prices[min_idx]).
    if len(prices) < 2:
        return None

    min_idx = 0
    best_profit = 0
    best_buy_session = None
    best_sell_session = None

    for idx in range(1, len(prices)):
        current_price = prices[idx]
        profit = current_price - prices[min_idx]
        if profit > best_profit:
            best_profit = profit
            best_buy_session = min_idx + 1
            best_sell_session = idx + 1

        if current_price < prices[min_idx]:
            min_idx = idx

    if best_profit <= 0:
        return None
    return (best_buy_session, best_sell_session, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        big_prices = make_big_prices(n)
        elapsed_sec = timeit.timeit(lambda: best_trade(big_prices), number=number)
        avg_ms = (elapsed_sec / number) * 1000.0
        list_bytes = sys.getsizeof(big_prices)
        results.append((n, avg_ms, list_bytes))
    return results