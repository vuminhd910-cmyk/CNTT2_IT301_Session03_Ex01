"""Chương trình CLI đối chiếu sổ quỹ ca trực Circle K Lê Lợi."""

from so_quy import (
    add_tx,
    balance,
    benchmark,
    make_book,
    money,
    running_balances,
    top_expenses,
    totals,
)


def _print_main_menu():
    """In menu chính."""
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def _parse_positive_int(raw):
    """Trả về số nguyên dương nếu hợp lệ, ngược lại trả về None."""
    s = raw.strip()
    if not s or not s.isdigit():
        return None
    val = int(s)
    return val if val > 0 else None


def _handle_view(book):
    """Chức năng 1: Xem sổ quỹ."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    sub = input("Chọn cách xem: ").strip()

    if sub == "1":
        bal_list = running_balances(book)
        for tx, bal in zip(book, bal_list):
            code, kind, amount = tx
            print(f"{code} | {kind} | {money(amount)} | số dư {money(bal)}")
    elif sub == "2":
        k = _parse_positive_int(input("Số giao dịch: "))
        if k is None:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        start = max(0, len(book) - k)
        for tx in reversed(book[start:]):
            code, kind, amount = tx
            print(f"{code} | {kind} | {money(amount)}")
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_add(book):
    """Chức năng 2: Ghi giao dịch."""
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind_text, amount_text)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_report(book):
    """Chức năng 3: Báo cáo."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    sub = input("Chọn báo cáo: ").strip()

    if sub == "1":
        total_thu, total_chi, end_bal = totals(book)
        print(f"Tổng thu: {money(total_thu)}")
        print(f"Tổng chi: {money(total_chi)}")
        print(f"Số dư: {money(end_bal)}")
    elif sub == "2":
        top3 = top_expenses(book, 3)
        if not top3:
            print("Chưa có khoản chi nào.")
            return
        for code, kind, amount in top3:
            print(f"{code} | {kind} | {money(amount)}")
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_benchmark():
    """Chức năng 4: Đo hiệu năng."""
    rows = benchmark([20000, 40000, 80000], number=20)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        ratio = f" (x{ms / prev_ms:.1f})" if prev_ms and prev_ms > 0 else ""
        print(f"{n} | {ms:.2f}{ratio} | {size_bytes}")
        prev_ms = ms


def main():
    """Vòng lặp điều khiển chính."""
    book = make_book()

    while True:
        _print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _handle_view(book)
        elif choice == "2":
            _handle_add(book)
        elif choice == "3":
            _handle_report(book)
        elif choice == "4":
            _handle_benchmark()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main() 