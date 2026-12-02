# PHÂN TÍCH VÀ THIẾT KẾ — CIRCLE K CASH BOOK CLI

## 1. Input / Output từng chức năng (trường hợp thường & bẫy dữ liệu)

- **Quỹ đầu ca:** `OPENING = 2.000.000đ`.
- **Cấu trúc mỗi giao dịch:** `[ma_gd, loai, so_tien]`, ví dụ `["GD001", "THU", 450000]`.
- **Định dạng tiền:** Phân tách hàng nghìn bằng dấu chấm kèm `đ`, ví dụ `2.000.000đ`, `0đ`.

### Chức năng 1 — Xem sổ quỹ
- **Menu phụ:** Chọn `1` (Toàn bộ kèm số dư) hoặc `2` (`k` giao dịch gần nhất).
- **Trường hợp 1 (Toàn bộ kèm số dư):**
  - *Input:* Lựa chọn `1`.
  - *Output:* Danh sách toàn bộ giao dịch theo thứ tự thời gian, mỗi dòng dạng `<MA> | <LOAI> | <TIEN> | số dư <SO_DU>`, tính trong **một lượt duyệt**. Nếu sổ rỗng, không in dòng giao dịch nào.
- **Trường hợp 2 (`k` giao dịch gần nhất):**
  - *Input:* Lựa chọn `2`, sau đó nhập số nguyên dương `k`.
  - *Output:* Tối đa `k` giao dịch cuối sổ, in theo thứ tự **mới nhất trước** (đảo ngược lát cắt cuối), định dạng `<MA> | <LOAI> | <TIEN>`.
- **Bẫy 2 (`k` không hợp lệ):** Nếu `k` không phải số nguyên dương (`0`, `-3`, `abc`, `1.5`, rỗng) $\rightarrow$ in `Lỗi: Số giao dịch phải là số nguyên dương` và quay lại menu chính.
- **Bẫy 5 (Menu phụ sai):** Chọn khác `1` và `2` $\rightarrow$ in `Lựa chọn không hợp lệ.` và quay lại menu chính.

### Chức năng 2 — Ghi giao dịch
- **Input:** Loại giao dịch (`THU` hoặc `CHI`, không phân biệt hoa/thường, có thể có khoảng trắng thừa) và số tiền (số nguyên dương).
- **Trường hợp thường:**
  - Mã tự sinh dạng `GD` + số thứ tự 3 chữ số (hoặc tăng dần theo số giao dịch hiện có/mã lớn nhất, ví dụ sau `GD006` là `GD007`).
  - Với `CHI`: kiểm tra `so_tien <= so_du_hien_tai`. Nếu hợp lệ, cập nhật số dư giảm đi `so_tien`.
  - *Output:* `Đã ghi <MA>. Số dư: <SO_DU_MOI>`.
- **Bẫy 1 (Chi vượt quỹ):** `loai == "CHI"` và `so_tien > so_du_hien_tai` $\rightarrow$ không thêm giao dịch, sổ giữ nguyên, báo `Lỗi: Không đủ tiền trong quỹ: số dư <SO_DU_HIEN_TAI>`. Nếu `so_tien == so_du_hien_tai` thì hợp lệ và số dư về `0đ`.
- **Bẫy 2 (Dữ liệu sai):**
  - Loại khác `THU`/`CHI` $\rightarrow$ báo lỗi loại không hợp lệ.
  - Số tiền là `0`, số âm (`-5`), số thực (`1.5`), hoặc chữ $\rightarrow$ báo lỗi số tiền không hợp lệ.

### Chức năng 3 — Báo cáo
- **Menu phụ:** Chọn `1` (Tổng thu, tổng chi, số dư) hoặc `2` (Top 3 khoản chi lớn nhất).
- **Trường hợp 1:**
  - *Output:* Tổng thu, tổng chi và số dư hiện tại (định dạng tiền `đ`).
- **Trường hợp 2:**
  - Lọc các giao dịch có `loai == "CHI"`, sắp xếp giảm dần theo `so_tien`, nếu bằng tiền thì giữ nguyên thứ tự xuất hiện trong sổ (`index` nhỏ hơn đứng trước), lấy tối đa 3 phần tử đầu mà không làm thay đổi thứ tự `book`.
  - *Output:* Danh sách tối đa 3 khoản chi lớn nhất.
- **Bẫy 4 (Chưa có khoản chi / ít hơn 3 khoản):** Nếu không có giao dịch `CHI` nào $\rightarrow$ in `Chưa có khoản chi nào.`.
- **Bẫy 5 (Menu phụ sai):** Chọn khác `1` và `2` $\rightarrow$ in `Lựa chọn không hợp lệ.` và quay lại menu chính.

### Chức năng 4 — Đo hiệu năng
- **Input:** Chạy với các kích thước `n = 20000, 40000, 80000` qua `make_big_book(n)`.
- **Output:** Bảng gồm `n`, thời gian tính số dư cuối bằng `timeit` (đơn vị `ms`), hệ số tăng khi gấp đôi `n`, và `sys.getsizeof(book)` (byte).

### Chức năng 5 — Thoát
- **Input:** Chọn `5`.
- **Output:** In `Chốt ca với số dư <SO_DU>. Tạm biệt!` và kết thúc vòng lặp chương trình.

### Bẫy 5 (Menu chính sai)
- Nhập khác `1`–`5` (chữ, số ngoài khoảng, rỗng) $\rightarrow$ in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

---

## 2. Luồng chương trình (Mã giả)

```text
KHỞI TẠO:
  book = make_book()

LẶP VÔ HẠN:
  In menu chính (1..5)
  Đọc lua_chon = input("Chọn chức năng (1-5): ").strip()

  NẾU lua_chon == "1":
    In menu phụ ("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    Đọc sub = input("Chọn cách xem: ").strip()
    NẾU sub == "1":
      Duyệt 1 lượt qua book với balance = OPENING, in từng dòng kèm số dư
    NGƯỢC LẠI NẾU sub == "2":
      Đọc k_raw; nếu không phải số nguyên dương -> in lỗi Bẫy 2, tiếp tục vòng lặp
      In tối đa k giao dịch cuối theo chiều ngược (mới nhất trước)
    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ."

  NGƯỢC LẠI NẾU lua_chon == "2":
    Đọc loai_raw, tien_raw
    Gọi add_tx(book, loai_raw, tien_raw) -> nếu lỗi in thông báo lỗi, nếu thành công in "Đã ghi <ma>. Số dư: <so_du>"

  NGƯỢC LẠI NẾU lua_chon == "3":
    In menu báo cáo (1. Tổng thu/chi/số dư, 2. Top 3 khoản chi)
    Đọc sub = input("Chọn báo cáo: ").strip()
    NẾU sub == "1": in tổng thu, tổng chi, số dư
    NGƯỢC LẠI NẾU sub == "2": lấy top 3 khoản chi (không sửa book); nếu rỗng in "Chưa có khoản chi nào."
    NGƯỢC LẠI: in "Lựa chọn không hợp lệ."

  NGƯỢC LẠI NẾU lua_chon == "4":
    Chạy benchmark cho n in [20000, 40000, 80000] và in bảng

  NGƯỢC LẠI NẾU lua_chon == "5":
    Tính balance = current_balance(book)
    In "Chốt ca với số dư " + fmt_vnd(balance) + ". Tạm biệt!"
    THOÁT

  NGƯỢC LẠI:
    In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."