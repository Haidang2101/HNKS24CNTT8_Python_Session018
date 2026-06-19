def display_orders(order_list):

    if len(order_list) == 0:
        print("He thong hien chua co don hang nao!")
        return

    print("--- DANH SACH DON HANG DAI LY ---")
    print(f"{'Ma don':<8}| {'Ten dai ly':<22}| {'Gia tri (VND)':>15} | Trang thai")
    print("-" * 65)

    for order in order_list:
        print(f"{order['id']:<8}| {order['name']:<22}| {order['price']:>15,} | {order['status']}")


def add_order(order_list):

    print("--- TAO MOI DON HANG ---")

    # Nhập mã đơn hàng, không được rỗng
    while True:
        ma_don = input("Nhap ma don hang: ").strip()
        if len(ma_don) == 0:
            print("Ma don hang khong duoc de trong!")
            continue
        break

    for order in order_list:
        if order["id"] == ma_don:
            print(f"[Loi]: Ma don hang nay da ton tai trong he thong! (ERR-01)")
            return

    while True:
        ten_dai_ly = input("Nhap ten dai ly: ").strip()
        if len(ten_dai_ly) == 0:
            print("Ten dai ly khong duoc de trong!")
            continue
        break

    while True:
        gia_tri_str = input("Nhap gia tri don hang (VND): ").strip()
        try:
            gia_tri = int(gia_tri_str)
        except ValueError:
            print("Gia tri don hang phai la so nguyen!")
            continue

        if gia_tri <= 0:
            print("Gia tri don hang phai lon hon 0!")
            continue
        break

    # Thêm đơn hàng mới, trạng thái mặc định Unpaid
    don_hang_moi = {
        "id": ma_don,
        "name": ten_dai_ly,
        "price": gia_tri,
        "status": "Unpaid"
    }
    order_list.append(don_hang_moi)
    print(f"[Thanh cong]: Don hang {ma_don} da duoc tao thanh cong!")


def update_payment_status(order_list):

    print("--- CAP NHAT TRANG THAI THANH TOAN ---")

    ma_can_cap_nhat = input("Nhap ma don hang can cap nhat: ").strip()

    for order in order_list:
        if order["id"] == ma_can_cap_nhat:
            print(f"Tim thay don hang cua: {order['name']} (Gia tri: {order['price']:,})")

            if order["status"] == "Unpaid":
                order["status"] = "Paid"
                print(f"[Thanh cong]: Don hang {ma_can_cap_nhat} da duoc cap nhat trang thai DA THANH TOAN!")
            else:
                print(f"[Loi]: Don hang nay da duoc thanh toan truoc do! (ERR-04)")
            return

    print(f"[Loi]: Khong tim thay don hang nao co ma [{ma_can_cap_nhat}]! (ERR-03)")


def calculate_revenue(order_list):

    tong_doanh_thu = 0

    for order in order_list:
        if order["status"] == "Paid":
            tong_doanh_thu += order["price"]

    if tong_doanh_thu >= 100000000:
        ty_le_chiet_khau = 5
    else:
        ty_le_chiet_khau = 0

    tien_chiet_khau = tong_doanh_thu * ty_le_chiet_khau / 100

    return (tong_doanh_thu, ty_le_chiet_khau, tien_chiet_khau)


def main():
    """
    Vong lap menu chinh, dieu huong nguoi dung den cac
    chuc nang xu ly tuong ung.

    Tham so: Khong co
    Tra ve: None
    """
    # Dữ liệu gốc khởi tạo trong hàm main
    orders = [
        {"id": "HD01", "name": "Dai ly Hoang Long", "price": 45000000, "status": "Paid"},
        {"id": "HD02", "name": "Tap hoa Minh Thu",  "price": 15000000, "status": "Unpaid"}
    ]

    while True:
        print("\n===== QUAN LY DON HANG - AGENT ORDER =====")
        print("1. Xem danh sach don hang hien co")
        print("2. Tao moi don hang dai ly")
        print("3. Cap nhat trang thai thanh toan")
        print("4. Tinh tong doanh thu & Chiet khau")
        print("5. Thoat chuong trinh")
        print("==========================================")

        # Bẫy lỗi khi nhập sai kiểu dữ liệu vào menu
        try:
            lua_chon = input("Moi chon chuc nang (1-5): ").strip()
        except Exception:
            print("Da xay ra loi khi nhap. Vui long thu lai.")
            continue

        if lua_chon == "1":
            display_orders(orders)

        elif lua_chon == "2":
            add_order(orders)

        elif lua_chon == "3":
            update_payment_status(orders)

        elif lua_chon == "4":
            tong_doanh_thu, ty_le_chiet_khau, tien_chiet_khau = calculate_revenue(orders)
            print("--- BAO CAO TAI CHINH DOANH NGHIEP ---")
            print(f"+ Tong doanh thu thuc te (Da thanh toan): {tong_doanh_thu:,} VND")
            print(f"+ Ty le chiet khau ap dung: {ty_le_chiet_khau}%")
            print(f"+ So tien chiet khau dai ly nhan lai: {tien_chiet_khau:,.0f} VND")

        elif lua_chon == "5":
            print("Cam on ban da su dung phan mem!")
            print("[Chuong trinh ket thuc]")
            break

        else:
            print("Lua chon khong hop le, vui long nhap so tu 1-5!")


if __name__ == "__main__":
    main()