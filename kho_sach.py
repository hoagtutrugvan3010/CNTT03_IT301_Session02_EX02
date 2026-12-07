"""Module nghiệp vụ cho Fahasa Stock CLI.

Các hàm ở đây không gọi input() hay print().
Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Trả về bản sao của danh sách sách mẫu (có sẵn, giữ nguyên)."""
    return [list(sach) for sach in SAMPLE_BOOKS]


def format_money(so_tien):
    """Định dạng tiền: 1250000 -> '1.250.000đ'."""
    return f"{so_tien:,}".replace(",", ".") + "đ"


def parse_positive_int(text, ten_truong):
    """Đổi chuỗi thành số nguyên dương.

    Báo ValueError("<ten_truong> phải là số nguyên dương") nếu chuỗi là
    0, số âm, số thập phân, chữ hoặc bỏ trống.
    """
    text = str(text).strip()
    if text.isascii() and text.isdigit() and int(text) > 0:
        return int(text)
    raise ValueError(f"{ten_truong} phải là số nguyên dương")


def find_book(books, ma):
    """Tìm sách theo mã (không phân biệt hoa thường). Không thấy trả về None."""
    ma = str(ma).strip().upper()
    for sach in books:
        if sach[0] == ma:
            return sach
    return None


def total_stock(books):
    """Trả về (số đầu sách, tổng số cuốn, tổng trị giá tồn kho). O(n)."""
    so_cuon = 0
    tri_gia = 0
    for sach in books:
        so_cuon += sach[2]
        tri_gia += sach[2] * sach[3]
    return len(books), so_cuon, tri_gia


def add_book(books, ma, ten, gia, so_luong):
    """Thêm một đầu sách mới vào cuối kho và trả về mã đã chuẩn hóa.

    Mã được đổi sang chữ in hoa và bỏ khoảng trắng hai đầu.
    Báo ValueError với đúng một trong các thông báo sau:
    - "Mã sách không được để trống"
    - "Mã sách đã tồn tại"
    - "Tên sách không được để trống"
    - "Giá bán phải là số nguyên dương"
    - "Số lượng phải là số nguyên dương"
    Khi có lỗi, kho giữ nguyên.
    """
    ma = str(ma).strip().upper()
    ten = str(ten).strip()

    if ma == "":
        raise ValueError("Mã sách không được để trống")
    if find_book(books, ma) is not None:
        raise ValueError("Mã sách đã tồn tại")
    if ten == "":
        raise ValueError("Tên sách không được để trống")
    gia_so = parse_positive_int(gia, "Giá bán")
    so_luong_so = parse_positive_int(so_luong, "Số lượng")

    books.append([ma, ten, so_luong_so, gia_so])
    return ma


def import_stock(books, ma, so_luong):
    """Nhập thêm sách cho đầu sách đã có (cộng dồn) và trả về số tồn mới.

    Báo ValueError nếu số lượng không hợp lệ hoặc mã không có trong kho.
    """
    so_luong_so = parse_positive_int(so_luong, "Số lượng")
    sach = find_book(books, ma)
    if sach is None:
        ma_chuan = str(ma).strip().upper()
        raise ValueError(f"Mã sách {ma_chuan} không có trong kho")
    sach[2] += so_luong_so
    return sach[2]


def sell_book(books, ma, so_luong):
    """Bán sách: trừ tồn và trả về số cuốn còn lại.

    Báo ValueError với một trong các thông báo:
    - "Số lượng phải là số nguyên dương"
    - "Mã sách <MÃ> không có trong kho"
    - "Không đủ sách: còn <n> cuốn"
    Khi có lỗi, tồn giữ nguyên. Bán đúng bằng số tồn thì còn 0 cuốn.
    """
    so_luong_so = parse_positive_int(so_luong, "Số lượng")
    sach = find_book(books, ma)
    if sach is None:
        ma_chuan = str(ma).strip().upper()
        raise ValueError(f"Mã sách {ma_chuan} không có trong kho")
    if so_luong_so > sach[2]:
        raise ValueError(f"Không đủ sách: còn {sach[2]} cuốn")
    sach[2] -= so_luong_so
    return sach[2]


def top_books(books, k=3):
    """Trả về k đầu sách tồn nhiều nhất, không làm thay đổi thứ tự của kho.

    Sắp xếp trên một bản sao danh sách (sorted). sorted ổn định nên các sách
    tồn bằng nhau vẫn giữ thứ tự như trong kho.
    """
    ban_sao = sorted(books, key=lambda sach: -sach[2])
    return ban_sao[:k]