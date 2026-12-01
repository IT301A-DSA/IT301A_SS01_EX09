"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""

CHU_SO = "0123456789"


def _is_two_digits(chunk):
    """True nếu chuỗi `chunk` gồm đúng hai ký tự, cả hai đều là chữ số 0-9."""
    return len(chunk) == 2 and chunk[0] in CHU_SO and chunk[1] in CHU_SO


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None

    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        return None
    if not (_is_two_digits(text[:2]) and _is_two_digits(text[3:])):
        return None

    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24 
    invalid = 0

    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)

    peak_hour = 0
    for hour in range(1, 24):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    peak_count = counts[peak_hour]
    if peak_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."

    return (f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
            f"({peak_count} đơn). Bỏ qua {invalid} dòng lỗi.")


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))