"""Chương trình menu Fahasa Stock CLI."""

import sys

import kho_sach
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure") and not sys.stdin.isatty():
    sys.stdin.reconfigure(encoding="utf-8")

THONG_BAO_SAI_MENU = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
THONG_BAO_THOAT = "Đã đóng sổ kho. Hẹn gặp lại!"


def in_menu():
    """In menu chính."""
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def dinh_dang_sach(sach):
    """Chuỗi hiển thị một đầu sách: mã | tên | tồn | giá."""
    return f"{sach[0]} | {sach[1]} | tồn {sach[2]} | {kho_sach.format_money(sach[3])}"


def xem_kho(books):
    """Chức năng 1."""
    for stt, sach in enumerate(books, start=1):
        print(f"{stt}. {dinh_dang_sach(sach)}")
    so_dau, so_cuon, tri_gia = kho_sach.total_stock(books)
    print(f"Tổng: {so_dau} đầu sách, {so_cuon} cuốn, trị giá {kho_sach.format_money(tri_gia)}")


def nhap_sach(books):
    """Chức năng 2."""
    ma = input("Mã sách: ").strip().upper()
    sach = kho_sach.find_book(books, ma)

    if sach is not None:
        print(f"Mã đã có: {sach[1]} (tồn {sach[2]}).")
        so_luong = input("Số lượng nhập thêm: ")
        try:
            ton_moi = kho_sach.import_stock(books, ma, so_luong)
        except ValueError as loi:
            print(f"Lỗi: {loi}")
            return
        print(f"Đã cộng thêm sách. Tồn mới: {ton_moi}.")
    else:
        ten = input("Tên sách: ")
        gia = input("Giá bán (đồng): ")
        so_luong = input("Số lượng nhập: ")
        try:
            ma_moi = kho_sach.add_book(books, ma, ten, gia, so_luong)
        except ValueError as loi:
            print(f"Lỗi: {loi}")
            return
        print(f"Đã thêm sách mới {ma_moi}. Kho có {len(books)} đầu sách.")


def ban_sach(books):
    """Chức năng 3."""
    ma = input("Mã sách: ").strip().upper()
    so_luong = input("Số lượng bán: ")
    try:
        con_lai = kho_sach.sell_book(books, ma, so_luong)
    except ValueError as loi:
        print(f"Lỗi: {loi}")
        return
    print(f"Đã bán sách. Còn lại: {con_lai} cuốn.")


def xem_top_3(books):
    """Chức năng 4."""
    print("Top 3 sách tồn nhiều nhất:")
    for stt, sach in enumerate(kho_sach.top_books(books, 3), start=1):
        print(f"{stt}. {dinh_dang_sach(sach)}")


def main():
    """Vòng lặp menu, không dừng vì lỗi ở bất kỳ thao tác nào."""
    books = kho_sach.make_books()
    hop_le = ("1", "2", "3", "4", "5")

    while True:
        in_menu()
        try:
            lua_chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print(THONG_BAO_THOAT)
            break

        if lua_chon not in hop_le:
            print(THONG_BAO_SAI_MENU)
            print()
            continue

        if lua_chon == "5":
            print(THONG_BAO_THOAT)
            break

        try:
            if lua_chon == "1":
                xem_kho(books)
            elif lua_chon == "2":
                nhap_sach(books)
            elif lua_chon == "3":
                ban_sach(books)
            elif lua_chon == "4":
                xem_top_3(books)
        except EOFError:
            print(THONG_BAO_THOAT)
            break
        except Exception as loi:  
            print(f"Lỗi: {loi}")

        print()


if __name__ == "__main__":
    main()