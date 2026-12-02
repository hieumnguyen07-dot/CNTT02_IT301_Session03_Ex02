"""Giao diện dòng lệnh (CLI) cho hệ thống quản lý kho sách Fahasa Nguyễn Huệ."""

from kho_sach import (
    add_book,
    find_book_index,
    format_vnd,
    make_books,
    restock_book,
    sell_book,
    top3_books,
    view_books,
)


def print_menu():
    """In menu chức năng chính."""
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def handle_view(books):
    """Xử lý chức năng 1: Xem kho sách."""
    lines, summary = view_books(books)
    for line in lines:
        print(line)
    print(summary)


def handle_restock_or_add(books):
    """Xử lý chức năng 2: Nhập sách (cộng dồn nếu mã đã có, thêm mới nếu chưa có)."""
    raw_code = input("Mã sách: ")
    code_upper = raw_code.strip().upper()
    idx = find_book_index(books, code_upper)

    if idx != -1:
        existing_title = books[idx][1]
        existing_qty = books[idx][2]
        print(f"Mã đã có: {existing_title} (tồn {existing_qty}).")
        raw_add_qty = input("Số lượng nhập thêm: ")
        _, message = restock_book(books, code_upper, raw_add_qty)
        print(message)
    else:
        raw_title = input("Tên sách: ")
        raw_price = input("Giá bán (đồng): ")
        raw_qty = input("Số lượng nhập: ")
        _, message = add_book(books, code_upper, raw_title, raw_price, raw_qty)
        print(message)


def handle_sell(books):
    """Xử lý chức năng 3: Bán sách."""
    raw_code = input("Mã sách: ")
    raw_qty = input("Số lượng bán: ")
    _, message = sell_book(books, raw_code, raw_qty)
    print(message)


def handle_top3(books):
    """Xử lý chức năng 4: Top 3 sách tồn nhiều nhất."""
    print("Top 3 sách tồn nhiều nhất:")
    top_items = top3_books(books)
    for rank, book in enumerate(top_items, start=1):
        code, title, qty, price = book[0], book[1], book[2], book[3]
        print(f"{rank}. {code} | {title} | tồn {qty} | {format_vnd(price)}")


def run():
    """Vòng lặp chính của chương trình CLI."""
    books = make_books()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_view(books)
        elif choice == "2":
            handle_restock_or_add(books)
        elif choice == "3":
            handle_sell(books)
        elif choice == "4":
            handle_top3(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()
