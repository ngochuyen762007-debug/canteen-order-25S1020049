Python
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
    pass


def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căng tin")
    print("Thêm M01 (2 cái):", them_vao_gio("M01", 2))
    print("Thêm M99 (không tồn tại):", them_vao_gio("M99", 1))
    print("Giỏ hàng:", gio_hang)