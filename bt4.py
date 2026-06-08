product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
while True:
    print("===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i, product in enumerate(product_list, start=1):
                quantity = product["quantity"]
                if quantity == 0:
                    status = "Hết hàng"
                elif quantity <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_buy = input("Nhập số lượng khách mua: ").strip()
                if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                    print("Số lượng mua không hợp lệ!")
                    break
                quantity_buy = int(quantity_buy)
                if quantity_buy > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán!")
                    break
                product["quantity"] -= quantity_buy
                product["sold"] += quantity_buy
                total_money = quantity_buy * product["price"]
                print("Bán sản phẩm thành công!")
                print(f"Khách cần thanh toán: {total_money:,} VNĐ")
                break
        if not found:
            print("Không tìm thấy sản phẩm cần bán!")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_add = input("Nhập số lượng nhập thêm: ").strip()
                if not quantity_add.isdigit() or int(quantity_add) <= 0:
                    print("Số lượng nhập kho không hợp lệ!")
                    break
                quantity_add = int(quantity_add)
                product["quantity"] += quantity_add
                print("Nhập kho thành công!")
                print(f"Số lượng tồn kho mới: {product['quantity']}")
                break
        if not found:
            print("Không tìm thấy sản phẩm cần nhập kho!")

    elif choice == "4":
        total_revenue = 0
        max_sold = 0
        best_product = None
        for product in product_list:
            total_revenue += product["price"] * product["sold"]
            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_product = product
        if total_revenue == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for i, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]
                print(
                    f"{i}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue:,} VNĐ"
                )
            print(f"Tổng doanh thu: {total_revenue:,} VNĐ")
            if best_product:
                print(
                    f"Sản phẩm bán chạy nhất: "
                    f"{best_product['product_name']}"
                )

    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")