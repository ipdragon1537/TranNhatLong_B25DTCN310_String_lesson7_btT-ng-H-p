raw_data = "  eMP-001; nguyen van a ;0987654321;sale | Emp-002;  Tran Thi B; 0912-345-678 ; mkt   | EMP-003 ; le van C ; 0988abc123 ; IT  "
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm thông tin nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    if choice == "1":
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data) 
    elif choice == "2":
        employees = raw_data.split("|")
        print("\nID\t\t| HỌ TÊN\t\t| ĐIỆN THOẠI\t| PHÒNG BAN")
        print("-" * 70)
        valid_count = 0
        total_count = len(employees)
        for emp in employees:
            info = emp.split(";")
            emp_id = info[0].strip().upper()
            name = info[1].strip().title()
            phone = info[2].strip()
            department = info[3].strip().upper()
            clean_phone = ""
            for char in phone:
                if char.isdigit():
                    clean_phone += char
            if len(clean_phone) == 10:
                valid_count += 1
            else:
                clean_phone = "Sai dinh dang"
            print(f"{emp_id}\t| {name}\t| {clean_phone}\t| {department}")
        print(f"\n=> BÁO CÁO: Đã xử lý thành công {valid_count}/{total_count} nhân viên.")
    elif choice == "3":
        search_id = input("\nNhập mã nhân viên cần tìm (VD: EMP-001): ").strip().upper()
        employees = raw_data.split("|")
        found = False
        for emp in employees:
            info = emp.split(";")
            emp_id = info[0].strip().upper()
            if emp_id == search_id:
                name = info[1].strip().title()
                phone = info[2].strip()
                department = info[3].strip().upper()
                clean_phone = ""
                for char in phone:
                    if char.isdigit():
                        clean_phone += char
                if len(clean_phone) != 10:
                    clean_phone = "Sai dinh dang"  
                print("\n[Đã tìm thấy nhân viên]:")
                print(f"ID: {emp_id}")
                print(f"Họ tên: {name}")
                print(f"Điện thoại: {clean_phone}")
                print(f"Phòng ban: {department}")
                found = True
                break
        if not found:
            print("Không tìm thấy nhân viên phù hợp.")
    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")