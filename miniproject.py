products = [
    {"id": "P01", "name": "Coca Cola", "price": 15000},
    {"id": "P02", "name": "Banh mi",   "price": 20000}
]


def show_products(products_list):
    if len(products_list) == 0:
        print("Cua hang hien chua co san pham nao!")
        return

    print("--- DANH SACH SAN PHAM ---")
    print("ID | Ten san pham | Gia ban")
    print("-" * 35)
    for sp in products_list:
        print(f"{sp['id']} | {sp['name']} | {sp['price']}")


def add_product(products_list):
    print("--- THEM SAN PHAM MOI ---")

    while True:
        ma = input("Nhap ma san pham (ID): ").strip()
        if len(ma) == 0:
            print("Ma san pham khong duoc de trong!")
        else:
            break

    while True:
        ten = input("Nhap ten san pham: ").strip()
        if len(ten) == 0:
            print("Ten san pham khong duoc de trong!")
        else:
            break

    while True:
        gia_str = input("Nhap gia ban: ").strip()
        if not gia_str.isdigit() or int(gia_str) <= 0:
            print("Gia ban phai lon hon 0!")
        else:
            break

    products_list.append({"id": ma, "name": ten, "price": int(gia_str)})
    print("Them san pham thanh cong!")


def update_price(products_list):
    print("--- CAP NHAT GIA SAN PHAM ---")

    ma = input("Nhap ma san pham can sua gia: ").strip()

    for sp in products_list:
        if sp["id"] == ma:
            print(f"Tim thay san pham: {sp['name']} (Gia hien tai: {sp['price']})")

            while True:
                gia_str = input("Nhap gia moi: ").strip()
                if not gia_str.isdigit() or int(gia_str) <= 0:
                    print("Gia ban phai lon hon 0!")
                else:
                    break

            sp["price"] = int(gia_str)
            print("Cap nhat gia thanh cong!")
            return

    print(f"Khong tim thay san pham co ma [{ma}]!")


def main():
    while True:
        print("\n===== QUAN LY CUA HANG - MINI STORE =====")
        print("1. Xem danh sach san pham hien co")
        print("2. Them moi mot san pham")
        print("3. Cap nhat gia san pham theo ID")
        print("4. Thoat chuong trinh")
        print("==========================================")

        lua_chon = input("Moi ban chon chuc nang (1-4): ").strip()

        if lua_chon == "1":
            show_products(products)
        elif lua_chon == "2":
            add_product(products)
        elif lua_chon == "3":
            update_price(products)
        elif lua_chon == "4":
            print("Cam on ban da su dung phan mem!")
            print("[Chuong trinh ket thuc]")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1-4!")


main()
