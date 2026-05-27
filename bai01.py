"""
Input
    choice: lựa chọn menu (string)
    product_id: mã sản phẩm (string)
    product_name: tên sản phẩm (string)
    quantity, price, new_quantity: số lượng, đơn giá (string → int)
Output
    Hiển thị danh sách giỏ hàng
    Tổng số lượng, tổng tiền
    Thông báo thêm / sửa / xóa thành công hoặc lỗi dữ liệu
Đề xuất giải pháp
    Dùng list để lưu giỏ hàng
    Dùng:
        append() để thêm sản phẩm
        remove() để xóa
        enumerate() để đánh số thứ tự
        isdigit() để kiểm tra dữ liệu số
    Kiểm tra tính hợp lệ...
Các bước:
    Hiển thị menu
    Người dùng chọn chức năng
    Thực hiện:
        Xem giỏ hàng
        Thêm sản phẩm
        Cập nhật số lượng
        Xóa sản phẩm
    Lặp lại đến khi chọn thoát

"""

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("""
\n+===================================================+
|           SHOPEE CART MANAGEMENT SYSTEM           |
+===================================================+
| [1] Xem chi tiet gio hang & Tinh tong tien        |
| [2] Them san pham moi / Cong don so luong         |
| [3] Cap nhat so luong cua mot san pham            |
| [4] Xoa san pham khoi gio hang                    |
| [5] Thoat chuong trinh                            |
+===================================================+
""")

    choice = input("Moi ban chon chuc nang (1-5): ").strip()

    if choice == "1":
        print("\n--- CHI TIET GIO HANG ---")
        print("STT | Ma SP  | Ten San Pham           | SL | Don Gia     | Thanh Tien")

        total_quantity = 0
        total_price = 0

        for index, item in enumerate(cart_items):
            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            total_all = quantity * price

            total_quantity += quantity
            total_price += total_all

            print(f"{index+1:<3} | {product_id:<6} | {product_name:<22} | {quantity:<2} | {price:>10,}đ | {total_all:>10,}đ")

        print(f"\nTong so luong san pham trong gio: {total_quantity}")
        print(f"TONG TIEN THANH TOAN: {total_price:,}đ")

    elif choice == "2":
        product_id = input("Nhap ma san pham: ").strip()
        product_name = input("Nhap ten san pham: ").strip()

        quantity = input("Nhap so luong: ").strip()
        price = input("Nhap don gia: ").strip()

        if not quantity.isdigit() or not price.isdigit():
            print("So luong va don gia phai la so")
            continue

        quantity = int(quantity)
        price = int(price)

        if quantity <= 0 or price < 0:
            print("So luong hoac don gia khong hop le!!")
            continue

        found = False

        for item in cart_items:
            if item[0] == product_id:
                item[2] += quantity
                found = True
                print("Da cong don so luong san pham!!")
                break

        if found == False:
            cart_items.append([product_id, product_name, quantity, price])
            print("Da them san pham moi vao cuoi gio hang!!")

    elif choice == "3":
        product_id = input("Nhap ma san pham can cap nhat: ").strip()

        new_quantity = input("Nhap so luong moi: ").strip()

        if not new_quantity.isdigit():
            print("So luong phai la so")
            continue

        new_quantity = int(new_quantity)

        if new_quantity <= 0:
            print("So luong khong hop le")
            continue

        found = False

        for item in cart_items:
            if item[0] == product_id:
                item[2] = new_quantity
                found = True
                print("Cap nhat so luong thanh cong")
                break

        if found == False:
            print("Ma san pham khong ton tai trong gio hang")

    elif choice == "4":
        product_id = input("Nhap ma san pham can xoa: ").strip()

        found = False

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Da xoa san pham khoi gio hang")
                break

        if found == False:
            print("Ma san pham khong ton tai trong gio hang")

    elif choice == "5":
        print("Thoat chuong trinh...")
        break

    else:
        print("Lua chon khong hop le, vui long nhap tu 1-5")
