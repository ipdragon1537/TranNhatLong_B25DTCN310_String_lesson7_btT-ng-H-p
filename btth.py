raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    match choice:
        case '1':
            print(f"Chuỗi dữ liệu gốc hiện tại:\n{raw_input}")
        case '2':
            info = raw_input.strip().split(" ; ")
            name = info[0].strip().title()
            birth_date = int(info[1].strip())
            age = 2026 - birth_date
            print("[KẾT QUẢ CHUẨN ĐOÁN DỮ LIỆU]")
            print(f"-Họ và tên:{name}")
            print(f"-Tuổi:{age}")
        case '3':
            info = raw_input.split(";")
            name = info[0].strip().title()
            year_str = info[1].strip()
            name_parts = name.split()
            first_name = name_parts[0]
            middle_name = " ".join(name_parts[1:-1])
            last_name = name_parts[-1]
            email_prefix = first_name[0] + "".join([p[0] for p in middle_name.split()]) + last_name
            email = f"{email_prefix.lower()}@company.com"
            id_code = last_name.upper() + year_str[-2:]
            print("\n" + "=" * 30)
            print(f"| {'THẺ THÀNH VIÊN':^26} |")
            print("|" + "-" * 28 + "|")
            print(f"| Mã ID: {id_code:<19} |")
            print(f"| Họ tên: {name:<18} |")
            print(f"| Email: {email:<19} |")
            print("=" * 30)
        case '4':
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn ko hợp lệ")

