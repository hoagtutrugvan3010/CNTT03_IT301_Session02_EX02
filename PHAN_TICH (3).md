# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Input: không có|Output thường: mỗi đầu sách một dòng số thứ tự. mã | tên | tồn x | giá, vuối cùng là tổng: <a> đầu sách, <b> cuốn, trị giá <c>. với 5 sách mẫu: 5 đầu sách, 74 cuốn, trị giá 6870000đ | Bẫy: kho rỗng thì không in dòng sách nào, tổng là 0 đầu sách, 0 cuốn, trị giá 0đ|
| 2 | Input: mã sách. Rồi tùy mã đã có hay chưa:
Mã đã có (gõ fb005 vẫn nhận ra vì đổi sang chữ in hoa): in Mã đã có: <tên> (tồn <n>)., hỏi số lượng nhập thêm, cộng dồn vào dòng cũ (không tạo dòng mới). Output: Đã cộng thêm sách. Tồn mới: <n>.
Mã mới: hỏi tên, giá bán, số lượng, thêm vào cuối kho. Output: Đã thêm sách mới <mã>. Kho có <n> đầu sách|Bẫy 1 (số lượng, giá sai): 0, -2, 2.5, abc, bỏ trống thì in Lỗi: Số lượng phải là số nguyên dương (hoặc Lỗi: Giá bán phải là số nguyên dương), kho giữ nguyên |Bẫy 3 (thêm sách mới thiếu thông tin): mã trống, mã đã có, tên trống thì add_book báo ValueError với thông báo trong docstring, main.py in Lỗi: <thông báo>, kho giữ nguyên |
| 3 | Input: mã sách, số lượng bán| Output thường: trừ tồn và in số cuốn còn lại. bán đúng bằng số tồn thì còn 0 cuốn| Bẫy 1: số lượng là 0, -2, 2.5, abc hoặc trống thì Lỗi: Số lượng phải là số nguyên dương|
| 4 | Input: không có| Output: Top 3 sách tồn nhiều nhất: rồi 3 dòng, nhiều trước. tồn bằng nhau thì giữ thứ tự trong kho (với mẫu: FB002 rồi FB004 đều tồn 25, sau đó FB001 tồn 12). thứ tự của kho không đổi sau khi xem| Bẫy: kho ít hơn 3 đầu sách thì chỉ in bấy nhiêu dòng|
| Menu | | | |

## 2. Luồng chương trình
- books = make_books()
lặp mãi:
    in menu
    nhập lua_chon
    nếu lua_chon không phải 1..5:
        in "Lựa chọn không hợp lệ..." ; quay lại đầu vòng lặp
    nếu lua_chon == 1: in từng sách, in tổng
    nếu lua_chon == 2: nhập mã
                       nếu mã có trong kho: hỏi số lượng, cộng dồn
                       ngược lại: hỏi tên, giá, số lượng, gọi add_book
                       nếu ValueError thì in "Lỗi: ..."
    nếu lua_chon == 3: nhập mã, số lượng, gọi sell_book
                       nếu ValueError thì in "Lỗi: ..."
    nếu lua_chon == 4: gọi top_books, in 3 dòng
    nếu lua_chon == 5: in lời chào, thoát vòng lặp

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|Xem kho | O(n)|duyệt từng sách để in và cộng số cuốn, trị giá |