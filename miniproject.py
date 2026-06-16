products = [
    {"id": "P01", "name": "Coca Cola", "price": 15000},
    {"id": "P02", "name": "Banh mi",   "price": 20000}
]

#c1
def show_products(products_list):
    if len(products_list) == 0:
        print("Cua hang hien chua co san pham nao!")
        return

    print("--- DANH SACH SAN PHAM ---")
    print(f"ID | Ten san pham | Gia ban")
    print("-" * 35)
    for sp in products_list:
        print(f"{sp['id']} | {sp['name']} | {sp['price']}")

#c2
def add_product(products_list):
    print("--- THEM SAN PHAM MOI ---")

    while True:
        ma = input("Nhap ma san pham (ID): ").strip()
        if len(ma) == 0:
            print("Ma san pham khong duoc de trong! Nhap lai: ", end="")
        else:
            break

    while True:
        ten = input("Nhap ten san pham: ").strip()
        if len(ten) == 0:
            print("Ten san pham khong duoc de trong! nhap lai: ", end="")
        else:
            break

    while True:
        gia_str = input("Nhap gia ban: ").strip()
        if not gia_str.isdigit() or int(gia_str) <= 0:
            print("Gia ban cua san pham phai lon hon 0! Nhap lai: ", end="")
        else:
            break

    products_list.append({"id": ma, "name": ten, "price": int(gia_str)})
    print("Them san pham thanh cong!")

#c3
def update_price(products_list):
    print("--- CAP NHAT GIA SAN PHAM ---")
    if len(products_list) == 0:
        print("Cua hang hien chua co san pham nao!")
        return
    ma = input("Nhap ma san pham can cap nhat gia: ").strip()
    for sp in products_list:
        if sp["id"] == ma:
            print(f"Tim thay san pham: {sp['name']} (Gia hien tai: {sp['price']})")
            

            while True:
                gia_str = input("Nhap gia moi: ").strip()
                if not gia_str.isdigit() or int(gia_str) <= 0:
                    print("Gia ban cua san pham phai lon hon 0! Nhap lai: ", end="")
                else:
                    break

            sp["price"] = int(gia_str)
            print("Cap nhat gia thanh cong!")
            return

#menu
def main_menu():
    products = []
    while True:
        print("\n--- QUAN LY CUA HANG ---")
        print("1. Hien thi danh sach san pham hien co")
        print("2. Them san pham moi")
        print("3. Cap nhat gia san pham")
        print("4. Thoat chuong trinh")
        choice = input("Chon chuc nang (1-4): ").strip()

        if choice == "1":
            show_products(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            update_price(products)
        elif choice == "4":
            print("Cam on ban da su dung chuong trinh!")
            break
        else:
            print("Lua chon khong hop le! Vui long chon lai.")

main_menu()            