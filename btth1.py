cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    choice = input(f"""\n\nSHOPEE CART MANAGEMENT SYSTEM
{"="*40}
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
{"="*40}
Mời bạn chọn chức năng (1-5): """)

    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue

    choice = int(choice)
    match choice:
        case 1:
            total_price = 0
            print("--- Chi tiet gio hang ---")
            print(f"{"STT":<5} | {"Ma SP":<5} | {"Ten san pham":<25} | {"SL":<5} | {"Don gia":<10} | {"Thanh tien":<5}")
            print("-"*70)
            for i, value in enumerate(cart_items, 1):
                total_price += value["number"]*value["price"]
                total_product = value["number"]*value["price"]
                print(f"{i:<5} | {value["id"]:<5} | {value["name"]:<25} | {value["number"]:<5} | {value["price"]:<10} | {total_product}")
            print("-"*70)
            print(f"Tong so luong san pham trong gio: {len(cart_items)}")
            print(f"Tong tien thanh toan: {total_price}")
        case 2:
            input_code_product = input("Moi ban nhap vao ma san pham: ").strip()
            input_name = input("Nhap ten san pham: ")
            input_number = int(input("Nhap so luong san pham: "))
            input_price = int(input("Nhap don gia san pham: "))
            for code_product in cart_items:
                if code_product.get("id") == input_code_product:
                    code_product["number"] += input_number
                    break
            else:
                cart_items.append({
                    "id": input_code_product,
                    "name": input_name,
                    "number": input_number,
                    "price": input_price
                })
        case 3:
            input_code_product_update = input("Nhap ma san pham can cap nhat: ").strip()
            for update_number in cart_items:
                if input_code_product_update == update_number["id"]:
                    while True:
                        new_number = int(input("Nhap so luong moi: "))
                        if new_number > 0:
                            update_number["number"] = new_number
                            print("Cap nhat so luong thanh cong!")
                            break
                        else:
                            print("So luong phai lon hon 0, vui long nhap lai!")
                    break
            else:
                print("Khong tim thay san pham!")
        case 4:
            input_code_product_del = input("Nhap ma san pham can xoa: ").strip()
            for i,del_product in enumerate(cart_items):
                if input_code_product_del == del_product["id"]:
                    del cart_items[i]
                    print("Da xoa san pham")
                    break
            else:
                print("Khong tim thay san pham can xoa")

        case 5:
            print("Thoat chuong trinh")
            break

        case _:
            print("Lua chon khong hop le, vui long nhap lai!")