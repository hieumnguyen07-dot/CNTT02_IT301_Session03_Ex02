
SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [row[:] for row in SAMPLE_BOOKS]


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_positive_int(raw_value):
    if raw_value is None:
        return None
    text = str(raw_value).strip()
    if not text:
        return None
    if not text.isdigit():
        return None
    value = int(text)
    return value if value > 0 else None


def find_book_index(books, book_code):
    if not book_code:
        return -1
    normalized = str(book_code).strip().upper()
    for idx, book in enumerate(books):
        if str(book[0]).strip().upper() == normalized:
            return idx
    return -1


def view_books(books):
    lines = []
    total_qty = 0
    total_value = 0

    for idx, book in enumerate(books, start=1):
        code, title, qty, price = book[0], book[1], book[2], book[3]
        total_qty += qty
        total_value += qty * price
        lines.append(f"{idx}. {code} | {title} | tồn {qty} | {format_vnd(price)}")

    summary = (
        f"Tổng: {len(books)} đầu sách, {total_qty} cuốn, "
        f"trị giá {format_vnd(total_value)}"
    )
    return lines, summary


def restock_book(books, book_code, raw_qty):
    qty = parse_positive_int(raw_qty)
    if qty is None:
        return False, "Lỗi: Số lượng phải là số nguyên dương"

    idx = find_book_index(books, book_code)
    if idx == -1:
        code_upper = str(book_code).strip().upper()
        return False, f"Lỗi: Mã sách {code_upper} không có trong kho"

    books[idx][2] += qty
    return True, f"Đã cộng thêm sách. Tồn mới: {books[idx][2]}."


def add_book(books, raw_code, raw_title, raw_price, raw_qty):
    code = "" if raw_code is None else str(raw_code).strip().upper()
    if not code:
        return False, "Lỗi: Mã sách không được để trống"

    if find_book_index(books, code) != -1:
        return False, f"Lỗi: Mã sách {code} đã tồn tại"

    title = "" if raw_title is None else str(raw_title).strip()
    if not title:
        return False, "Lỗi: Tên sách không được để trống"

    price = parse_positive_int(raw_price)
    if price is None:
        return False, "Lỗi: Giá bán phải là số nguyên dương"

    qty = parse_positive_int(raw_qty)
    if qty is None:
        return False, "Lỗi: Số lượng phải là số nguyên dương"

    books.append([code, title, qty, price])
    return True, f"Đã thêm sách mới {code}. Kho có {len(books)} đầu sách."


def sell_book(books, book_code, raw_qty):
    code_upper = "" if book_code is None else str(book_code).strip().upper()
    idx = find_book_index(books, code_upper)
    if idx == -1:
        return False, f"Lỗi: Mã sách {code_upper} không có trong kho"

    qty = parse_positive_int(raw_qty)
    if qty is None:
        return False, "Lỗi: Số lượng phải là số nguyên dương"

    current_qty = books[idx][2]
    if qty > current_qty:
        return False, f"Lỗi: Không đủ sách: còn {current_qty} cuốn"

    remaining = current_qty - qty
    books[idx][2] = remaining
    return True, f"Đã bán {qty} cuốn {code_upper}. Còn lại: {remaining} cuốn."


def top3_books(books):
    ranked = sorted(books, key=lambda item: item[2], reverse=True)
    return ranked[:3]
