# PHÂN TÍCH LỖI – `insertion_sort` (bảng "Shop cần hỗ trợ" Lazada)

Mã hiện tại có **hai lỗi**: (1) không lưu giá trị cần chèn ra biến, dùng `scores[i]` trực tiếp; (2) điều kiện vòng dịch là `j > 0` thay vì `j >= 0`.

## 1. Chạy tay mã hiện tại trên `[78, 92, 85, 64, 97]`

| Lượt i | `scores[i]` trước lần dịch đầu | Lần dịch đầu tiên | `scores[i]` sau lần dịch đầu | Ô bị dịch/ghi đè | List sau lượt |
|---|---|---|---|---|---|
| 1 | 92 | `j = 0`, `j > 0` sai nên không dịch; `scores[1] = scores[1]` | 92 | không | `[78, 92, 85, 64, 97]` |
| 2 | 85 | `j = 1`: `92 > 85` đúng → `scores[2] = scores[1]` | **92** (85 đã mất) | ô 2 | `[78, 92, 92, 64, 97]` |
| 3 | 64 | `j = 2`: `92 > 64` đúng → `scores[3] = scores[2]` | **92** (64 đã mất); `j = 1`: `92 > scores[3] = 92` sai, dừng | ô 3 | `[78, 92, 92, 92, 97]` |
| 4 | 97 | `j = 3`: `92 > 97` sai, không dịch | 97 | không | `[78, 92, 92, 92, 97]` |

Chi tiết lượt 2: sau khi dịch `j = 0` nên `j > 0` sai và vòng dừng; dòng `scores[j + 1] = scores[i]` gán `scores[1] = scores[2] = 92` (đã là 92 rồi). 85 không còn ở đâu trong list.

## 2. Dòng làm giá trị cần chèn bị mất

Do **không có biến `key`**: trong `while`, dòng `scores[j + 1] = scores[j]` ở lần dịch đầu tiên có `j + 1 == i`, tức là **ghi đè chính ô `scores[i]`**. Sau đó cả điều kiện `scores[j] > scores[i]` lẫn dòng `scores[j + 1] = scores[i]` đều đọc ô đã bị ghi đè (bây giờ chứa giá trị đã dịch), nên giá trị gốc (85, 64) mất. Chỉ mất khi **có ít nhất một lần dịch**: nếu không dịch lần nào thì ô `scores[i]` chưa bị ghi đè, `scores[j + 1] = scores[i]` chỉ gán lại giá trị cũ (lượt 1 và 4 ở trên vẫn đúng). Vì vậy bảng đã xếp sẵn cho kết quả đúng và lỗi lọt qua đợt kiểm thử.

## 3. Dòng làm không phần tử nào được chèn lên ô 0

`while j > 0 and ...`: khi `j = 0` vòng dừng ngay mà **chưa so sánh `scores[0]`**, nên `scores[0]` không bao giờ được dịch và không phần tử nào vào được ô 0. Phải là `j >= 0`.

Lượt chèn 55 vào `[61, 70, 84, 90]` (list `[61, 70, 84, 90, 55]`, i = 4):
- Với mã hiện tại đầy đủ (cả hai lỗi): `j = 3`: `90 > 55` → `scores[4] = 90`, mất 55; `j = 2`: `84 > scores[4] = 90` sai, dừng; `scores[3] = scores[4] = 90` → `[61, 70, 84, 90, 90]` (khớp kết quả console của đề).
- Nếu chỉ riêng lỗi `j > 0` (đã lưu `key = 55`): dịch 90, 84, 70 rồi `j = 0`, `j > 0` sai nên dừng dù `61 > 55`; `scores[1] = 55` → `[61, 55, 70, 84, 90]`: 55 nằm sau 61, **không lên đầu bảng**.

## 4. Mỗi lỗi ứng với bước nào?

| Lỗi | Bước của đặc tả |
|---|---|
| Không giữ lại giá trị đang chèn (thiếu `key = scores[i]`) | **B3** (giữ lại giá trị đang chèn) |
| Đặt `scores[i]` (đã bị ghi đè) thay vì giá trị đang chèn | **B5** (đặt giá trị đang chèn vào ô trống) |
| `j > 0` làm bỏ qua ô 0 | **B4** (đi hết list thì dừng, nghĩa là phải xét cả ô 0) |

## 5. Sau khi sửa, lượt chèn 55 vào `[61, 70, 84, 90]`

Dịch **4 phần tử** (90, 84, 70, 61 lần lượt sang phải), `key = 55` rồi đặt vào ô 0. Vòng dịch dừng vì **lối ra thứ hai: đi hết list** (`j` giảm xuống `-1`, điều kiện `j >= 0` sai). Không dừng vì gặp phần tử không lớn hơn, vì không có phần tử nào ≤ 55. Kết quả `[55, 61, 70, 84, 90]`.

## 6. Điều kiện viết ngược `scores[j] > key and j >= 0`

Khi `j` giảm xuống `-1` (chèn 55), vế đầu được tính trước: `scores[-1]` là **phần tử cuối của list** (Python cho phép chỉ số âm nên không báo `IndexError`), tức đọc nhầm một phần tử không thuộc phần đã xếp (ở đây là 90, so 90 > 55 đúng); sau đó vế `j >= 0` sai nên `and` cho sai và vòng vẫn dừng. Trong Python kết quả cuối vẫn đúng (`[55, 61, 70, 84, 90]`), nhưng là **đúng do may mắn**: có thêm một phép so sánh vô nghĩa với phần tử sai, và ở ngôn ngữ không cho chỉ số âm thì đây là lỗi truy cập ngoài biên (IndexError hoặc hành vi không xác định). Vì vậy phải để `j >= 0` đứng trước (đoản mạch): vế sau chỉ chạy khi `j` còn hợp lệ.

## 7. Thêm một shop vào cuối bảng đã xếp (n shop), gọi `insertion_sort` trên list n + 1 phần tử

Mỗi lượt trên phần đã xếp sẵn chỉ so sánh 1 lần (phần tử đứng trước không lớn hơn nên dừng ngay): n − 1 lượt → n − 1 phép so sánh. Lượt cuối (shop mới, i = n):
- **ít nhất 1 phép so sánh** (điểm shop mới ≥ shop cuối bảng, không dịch gì);
- **nhiều nhất n phép so sánh** (điểm thấp nhất, dịch cả n phần tử, vòng dừng vì hết list).

Tổng cho cả hàm: **ít nhất n**, **nhiều nhất 2n − 1** phép so sánh. Đã kiểm chứng với n = 4: thêm 95 → 4 phép so sánh; thêm 55 → 7 phép so sánh (= 2·4 − 1). Độ phức tạp: O(n) khi chỉ lệch một phần tử, so với O(n²) của trường hợp xấu nhất tổng quát; đó là lý do nhóm chọn Insertion sort.

## 8. Bốn bộ dữ liệu thử (mã cũ so với mã đã sửa, đã chạy thật)

| Bộ | Đầu vào | Kết quả mong đợi | Mã cũ | Mã đã sửa |
|---|---|---|---|---|
| List rỗng | `[]` | `[]` | `[]` | `[]` |
| Một phần tử | `[42]` | `[42]` | `[42]` | `[42]` |
| Điểm trùng | `[85, 70, 85, 70, 85]` | `[70, 70, 85, 85, 85]` | `[85, 70, 85, 85, 85]` (sai) | `[70, 70, 85, 85, 85]` |
| Nhỏ nhất ở cuối | `[61, 70, 84, 90, 55]` | `[55, 61, 70, 84, 90]` | `[61, 70, 84, 90, 90]` (sai) | `[55, 61, 70, 84, 90]` |

Ngoài ra đã so với `sorted()` trên 2.000 list ngẫu nhiên (độ dài 0 đến 12): mã đã sửa luôn trùng. Điểm trùng vẫn ổn định: phần tử bằng `key` không bị dịch vì điều kiện dùng `>` chứ không phải `>=`.
