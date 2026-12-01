# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str` dạng `"HH:MM"` | `int` 0..23, vd `"20:15"` → `20` | `" 09:05 "` → `9`; `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""` → `None` (không ném lỗi) |
| `count_by_hour(times)` | list `str`, có thể rỗng | `(counts, invalid)`: list 24 `int` và số dòng lỗi | Dòng lỗi chỉ làm `invalid` tăng 1; rỗng → `([0]*24, 0)` |
| `peak_hour_message(times)` | như trên | `str` `"Giờ cao điểm: HH:00 - HH:59 (k đơn). Bỏ qua m dòng lỗi."` | Bằng nhau → chọn giờ sớm hơn; giờ 0, 8 hiển thị `00`, `08`; không có đơn hợp lệ → `"Chưa có đơn hàng hợp lệ. Bỏ qua m dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ

Chỉ cần biết mỗi đơn thuộc giờ nào, và chỉ có 24 giờ. Mỗi đơn cộng 1 vào ô của giờ đó rồi bỏ đi, nên bộ nhớ luôn là 24 ô dù có bao nhiêu đơn.

Sau kịch bản chạy thử (chỉ ghi ô khác 0; 3 dòng lỗi: `24:10`, `07:60`, `9:05`):

| Giờ | 9 | 13 | 20 | 21 |
|---|---|---|---|---|
| Số đơn | 1 | 2 | 3 | 2 |

Ô lớn nhất là giờ 20 (3 đơn).

## 3. Các bước kiểm tra trong parse_hour

1. Không phải `str` → `None`.
2. `strip()` khoảng trắng hai đầu.
3. Độ dài khác 5 → `None`.
4. Ký tự thứ 3 khác `:` → `None`.
5. Bốn ký tự còn lại không đều là chữ số → `None`.
6. Đổi sang số bằng `int()`; giờ > 23 hoặc phút > 59 → `None`.
7. Ngược lại trả về giờ.

Phải kiểm tra hình dạng trước khi gọi `int()` vì `int("ab")` ném `ValueError` làm chương trình dừng, còn `int(" 9")`, `int("+9")` lại chấp nhận những chuỗi sai định dạng.

## 4. Mã giả của peak_hour_message

```
(counts, invalid) = count_by_hour(times)
peak_hour = 0
CHO hour TỪ 1 ĐẾN 23:
    NẾU counts[hour] > counts[peak_hour]:    # lớn hơn HẲN, không dùng >=
        peak_hour = hour
NẾU counts[peak_hour] == 0: TRẢ VỀ "Chưa có đơn hàng hợp lệ. ..."
TRẢ VỀ "Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 (...)"
```

Chọn giờ sớm hơn khi bằng nhau: duyệt từ giờ nhỏ lên lớn và chỉ đổi khi lớn hơn hẳn (`>`), nên giờ muộn bằng nhau không đè được giờ sớm.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với lưu tất cả các giờ rồi sắp xếp: thời gian O(n log n) và bộ nhớ O(n). Cách 24 ô đếm nhanh hơn và bộ nhớ không tăng theo số đơn.

## 6. Thêm khung giờ vắng nhất

Không cần thêm dữ liệu: quét thêm 24 ô, bỏ qua ô bằng 0, giữ giờ có số đếm nhỏ nhất (so sánh `<` để bằng nhau vẫn chọn giờ sớm hơn). Độ phức tạp không đổi: vẫn O(n) thời gian và O(1) bộ nhớ.