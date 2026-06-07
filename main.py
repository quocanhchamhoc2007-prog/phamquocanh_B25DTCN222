
import json

FILE_NAME = "data.json"
def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []

def save_data(student_list):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(
            student_list,
            file,
            indent=4,
            ensure_ascii=False
        )

def tinh_diem_tb(
        diem_toan,
        diem_ly,
        diem_hoa
):
    return round(
        (diem_toan + diem_ly + diem_hoa) / 3,
        2
    )
def xep_loai(diem_tb):

    if diem_tb < 5:
        return "Yeu"

    elif diem_tb < 7:
        return "Trung Binh"

    elif diem_tb < 8:
        return "Kha"

    else:
        return "Gioi"
def nhap_diem(mon):

    while True:

        try:
            diem = float(
                input(f"Nhap diem {mon}: ")
            )

            if 0 <= diem <= 10:
                return diem

            else:
                print(
                    "Diem phai trong khoang 0 -> 10"
                )

        except:
            print("Du lieu khong hop le!")

def hien_thi_danh_sach(student_list):

    if len(student_list) == 0:
        print("\nDanh sach rong!")
        return

    print("\n" + "=" * 110)

    print(
        f"{'ID':<10}"
        f"{'Ten':<25}"
        f"{'Toan':<12}"
        f"{'Ly':<12}"
        f"{'Hoa':<12}"
        f"{'Diem TB':<12}"
        f"{'Xep Loai'}"
    )

    print("=" * 110)

    for student in student_list:

        print(
            f"{student['id']:<10}"
            f"{student['ten']:<25}"
            f"{student['diem_toan']:<12}"
            f"{student['diem_ly']:<12}"
            f"{student['diem_hoa']:<12}"
            f"{student['diem_tb']:<12}"
            f"{student['xep_loai']}"
        )

    print("=" * 110)

def them_sinh_vien(student_list):

    ma_sv = input("Nhap ma sinh vien: ")

    # Kiểm tra trùng ID
    for student in student_list:

        if student["id"].lower() == ma_sv.lower():
            print("Ma sinh vien da ton tai!")
            return

    ten = input("Nhap ten sinh vien: ")

    diem_toan = nhap_diem("Toan")
    diem_ly = nhap_diem("Ly")
    diem_hoa = nhap_diem("Hoa")

    diem_tb = tinh_diem_tb(
        diem_toan,
        diem_ly,
        diem_hoa
    )

    student = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": diem_toan,
        "diem_ly": diem_ly,
        "diem_hoa": diem_hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai(diem_tb)
    }

    student_list.append(student)

    save_data(student_list)

    print("Them sinh vien thanh cong!")

def cap_nhat_sinh_vien(student_list):

    ma_sv = input(
        "Nhap ma sinh vien can cap nhat: "
    )

    for student in student_list:

        if student["id"].lower() == ma_sv.lower():

            print("\nNhap diem moi:")

            student["diem_toan"] = nhap_diem(
                "Toan"
            )

            student["diem_ly"] = nhap_diem(
                "Ly"
            )

            student["diem_hoa"] = nhap_diem(
                "Hoa"
            )

            student["diem_tb"] = tinh_diem_tb(
                student["diem_toan"],
                student["diem_ly"],
                student["diem_hoa"]
            )

            student["xep_loai"] = xep_loai(
                student["diem_tb"]
            )

            save_data(student_list)

            print("Cap nhat thanh cong!")

            return

    print("Khong tim thay sinh vien!")

def xoa_sinh_vien(student_list):

    ma_sv = input(
        "Nhap ma sinh vien can xoa: "
    )

    for student in student_list:

        if student["id"].lower() == ma_sv.lower():

            confirm = input(
                "Ban co chac muon xoa? (y/n): "
            )

            if confirm.lower() == "y":

                student_list.remove(student)

                save_data(student_list)

                print("Xoa thanh cong!")

            else:
                print("Da huy xoa!")

            return

    print("Khong tim thay sinh vien!")

def tim_kiem_sinh_vien(student_list):

    keyword = input(
        "Nhap ID hoac ten sinh vien: "
    ).lower()

    ket_qua = []

    for student in student_list:

        if (
            keyword in student["id"].lower()
            or
            keyword in student["ten"].lower()
        ):
            ket_qua.append(student)

    if len(ket_qua) == 0:

        print("Khong tim thay sinh vien!")

    else:

        hien_thi_danh_sach(ket_qua)

def sap_xep_danh_sach(student_list):

    print("\n1. Sap xep theo diem TB giam dan")
    print("2. Sap xep theo ten tang dan A-Z")

    choice = input("Nhap lua chon: ")

    if choice == "1":

        student_list.sort(key=lambda x: x["diem_tb"],reverse=True)

        print("Da sap xep theo diem TB!")

    elif choice == "2":

        student_list.sort(
            key=lambda x: x["ten"].lower()
        )

        print("Da sap xep theo ten!")

    else:
        print("Lua chon khong hop le!")
        return

    save_data(student_list)

    hien_thi_danh_sach(student_list)

def thong_ke_hoc_luc(student_list):

    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for student in student_list:

        if student["xep_loai"] == "Gioi":
            gioi += 1

        elif student["xep_loai"] == "Kha":
            kha += 1

        elif student["xep_loai"] == "Trung Binh":
            trung_binh += 1

        else:
            yeu += 1

    print("\n===== THONG KE =====")

    print(f"So sinh vien Gioi: {gioi}")
    print(f"So sinh vien Kha: {kha}")
    print(f"So sinh vien Trung Binh: {trung_binh}")
    print(f"So sinh vien Yeu: {yeu}")

def sinh_vien_max_min(student_list):

    if len(student_list) == 0:
        print("Danh sach rong!")
        return

    max_student = max(
        student_list,
        key=lambda x: x["diem_tb"]
    )

    min_student = min(
        student_list,
        key=lambda x: x["diem_tb"]
    )

    print("\n===== SINH VIEN DIEM CAO NHAT =====")

    hien_thi_danh_sach([max_student])

    print("\n===== SINH VIEN DIEM THAP NHAT =====")

    hien_thi_danh_sach([min_student])
def phan_loai_hoc_luc(student_list):

    if len(student_list) == 0:
        print("Danh sach rong!")
        return

    print("\n===== PHAN LOAI HOC LUC =====")

    for student in student_list:

        print(
            f"{student['id']} - "
            f"{student['ten']} - "
            f"{student['xep_loai']}"
        )

def menu():

    student_list = load_data()

    while True:

        print("\n========== MENU ==========")

        print("1. Hien thi danh sach sinh vien")
        print("2. Them moi sinh vien")
        print("3. Cap nhat thong tin sinh vien")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien")
        print("6. Sap xep danh sach sinh vien")
        print("7. Thong ke hoc luc")
        print("8. Sinh vien diem cao/thap nhat")
        print("9. Phan loai hoc luc")
        print("0. Thoat")

        choice = input("Nhap lua chon: ")

        if choice == "1":
            hien_thi_danh_sach(student_list)

        elif choice == "2":
            them_sinh_vien(student_list)

        elif choice == "3":
            cap_nhat_sinh_vien(student_list)

        elif choice == "4":
            xoa_sinh_vien(student_list)

        elif choice == "5":
            tim_kiem_sinh_vien(student_list)

        elif choice == "6":
            sap_xep_danh_sach(student_list)

        elif choice == "7":
            thong_ke_hoc_luc(student_list)

        elif choice == "8":
            sinh_vien_max_min(student_list)

        elif choice == "9":
            phan_loai_hoc_luc(student_list)

        elif choice == "0":

            print("Thoat chuong trinh!")

            break

        else:
            print("Lua chon khong hop le!")
menu()