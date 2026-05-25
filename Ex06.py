import random


def main():
    print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
    ten = input("Nhập tên bệnh nhân: ")
    gioi_tinh = input("Nhập giới tính: ")
    nam_sinh_raw = input("Nhập năm sinh: ")
    sdt = input("Nhập số điện thoại: ")
    email = input("Nhập email: ")
    trieu_chung = input("Nhập triệu chứng ban đầu: ")
    chi_phi_raw = input("Nhập chi phí khám: ")
    print()  
    nam_sinh = int(nam_sinh_raw)
    chi_phi = float(chi_phi_raw)

    so_ngau_nhien = random.randint(100, 999)
    ma_bn = f"BN{nam_sinh}{so_ngau_nhien}"

    print("--- THẺ BỆNH NHÂN ---")
    print(f"Mã BN         : {ma_bn}")
    print()  

    def get_type_str(var):
        return type(var).__name__

    print(f"Tên           : {ten} ({get_type_str(ten)})")
    print(f"Giới tính     : {gioi_tinh} ({get_type_str(gioi_tinh)})")
    print(f"Năm sinh      : {nam_sinh} ({get_type_str(nam_sinh)})")
    print(f"Điện thoại    : {sdt} ({get_type_str(sdt)})")
    print(f"Email         : {email} ({get_type_str(email)})")
    print(f"Triệu chứng   : {trieu_chung} ({get_type_str(trieu_chung)})")
    print(f"Chi phí       : {chi_phi} VND ({get_type_str(chi_phi)})")


if __name__ == "__main__":
    main()