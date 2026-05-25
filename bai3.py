'''
1. Phan tich Input / Output

Input:
- raw_data: chuoi du lieu nhan su
- lua chon menu
- ma nhan vien can tim

Du lieu chu yeu la string.

-----------------------------------

Output:
- Hien thi du lieu goc
- In bang du lieu da chuan hoa
- Tim kiem nhan vien theo ID
- Bao loi neu nhap sai

-----------------------------------

2. Huong giai quyet

- Dung while True de tao menu

- Chuc nang 1:
    + In raw_data

- Chuc nang 2:
    + Tach tung nhan vien bang dau |
    + Tach thong tin bang dau ;
    + Chuan hoa:
        ID -> upper()
        Ho ten -> title()
        Phong ban -> upper()

    + So dien thoai:
        - xoa dau -
        - neu co chu cai -> Invalid Format
        - neu hop le -> che 6 so dau

    + In bang bang f-string

- Chuc nang 3:
    + Nguoi dung nhap ma
    + strip() va upper()
    + Duyet tung nhan vien de tim
    + Neu thay -> in thong tin
    + Khong thay -> bao loi

- Chuc nang 4:
    + Thoat chuong trinh

-----------------------------------

3. Pseudocode

while True
    hien thi menu

    neu chon 1
        in du lieu goc

    neu chon 2
        tach va chuan hoa du lieu
        in bao cao

    neu chon 3
        nhap ma nhan vien
        tim kiem
        in ket qua

    neu chon 4
        thoat

    nguoc lai
        bao loi
'''

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:

    print("\n===== HE THONG QUAN LY NHAN SU =====")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa du lieu va in bao cao")
    print("3. Tim kiem nhan vien theo ma ID")
    print("4. Thoat chuong trinh")

    choice = input("Nhap lua chon: ")

    match choice:

        case "1":

            print("\nDu lieu goc:")
            print(raw_data)

        case "2":

            employees = raw_data.split("|")

            print("\n===== BAO CAO NHAN SU =====")

            print(f"{'ID':<15}{'HO TEN':<25}{'SO DT':<20}{'PHONG BAN'}")

            for emp in employees:

                info = emp.split(";")

                emp_id = info[0].strip().upper()

                full_name = info[1].strip().title()

                phone = info[2].strip().replace("-", "")

                department = info[3].strip().upper()

                if phone.isdigit():

                    phone = "******" + phone[-4:]

                else:

                    phone = "Invalid Format"

                print(f"{emp_id:<15}{full_name:<25}{phone:<20}{department}")

        case "3":

            search_id = input("Nhap ma nhan vien can tim: ")

            search_id = search_id.strip().upper()

            employees = raw_data.split("|")

            found = False

            for emp in employees:

                info = emp.split(";")

                emp_id = info[0].strip().upper()

                full_name = info[1].strip().title()

                phone = info[2].strip().replace("-", "")

                department = info[3].strip().upper()

                if phone.isdigit():

                    phone = "******" + phone[-4:]

                else:

                    phone = "Invalid Format"

                if search_id == emp_id:

                    found = True

                    print("\nThong tin nhan vien:")

                    print("ID:", emp_id)
                    print("Ho ten:", full_name)
                    print("So dien thoai:", phone)
                    print("Phong ban:", department)

            if found == False:

                print("Khong tim thay nhan vien")

        case "4":

            print("Thoat chuong trinh")
            break

        case _:

            print("Lua chon khong hop le, vui long nhap lai!")