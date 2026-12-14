
PHI_DONG_GOI = 10000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    pass



def xem_gio_hang():
    if not gio_hang:
        print("Giỏ hàng đang trống.")
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                thanh_tien = m["gia"] * so_luong
                tong_tien += thanh_tien
                print(f"- {m['ten']}: SL {so_luong} - Thành tiền: {thanh_tien}đ")
                break
    return tong_tien

def thanh_toan(tien_khach_dua):
    pass
if __name__ == "__main__":
    print("Đặt món căng tin")
    them_vao_gio("M01", 2)
    them_vao_gio("M03", 1)
    tong = xem_gio_hang()
    print("Tổng tiền các món:", tong)
    print("Thanh toán thiếu tiền (10000đ):", thanh_toan(10000))
    print("Thanh toán đủ (50000đ) - Tiền thừa:", thanh_toan(50000))
    print("Giỏ sau thanh toán:", gio_hang)