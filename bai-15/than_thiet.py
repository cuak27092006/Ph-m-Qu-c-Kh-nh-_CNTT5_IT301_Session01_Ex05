def loyal_customers(buyers, min_orders):
    """Trả về danh sách khách hàng thân thiết đã chuẩn hóa."""
    normalized = []

    for b in buyers:
        normalized.append(b.strip().upper())

    result = []

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()

    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh bằng cách sắp xếp và đếm từng nhóm."""
    normalized = []

    for b in buyers:
        normalized.append(b.strip().upper())

    normalized.sort()

    result = []
    i = 0

    while i < len(normalized):
        count = 1
        j = i + 1

        while j < len(normalized) and normalized[j] == normalized[i]:
            count += 1
            j += 1

        if count >= min_orders:
            result.append(normalized[i])

        i = j

    return result


if __name__ == "__main__":
    buyers = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]

    print("Danh sách đơn:", buyers)
    print("Kết quả count:", loyal_customers(buyers, 2))
    print("Kết quả fast:", loyal_customers_fast(buyers, 2))