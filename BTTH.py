raw_input = "   nGuyen vaN aN  ;  2004   "

choice = 0

while choice != 4:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiện thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("="*40)
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    # Chức năng 1:
    if choice == 1:
        print("\nDữ liệu gốc")
        print(raw_input)

    # Chức năng 2:
    elif choice == 2:
        member = raw_input.split(";")
        full_name = member[0].strip().title() #Nguyen Van An
        dob = int(member[1].strip())          #2004 ép kiểu dữ liệu để tính tuổi
        age = 2026 - dob                      
        print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]")
        print(f"- Họ và tên: {full_name}")
        print(f"Tuổi hiện tại: {age} tuổi")
    
    # Chức năng 3:
    elif choice == 3:
        member = raw_input.split(";")
        full_name = member[0].strip().title()
        # tạo email
        last_name = full_name[0:6]       #Nguyen
        middle_name = full_name[7:10]    #Van
        first_name = full_name[11:13]    #An
        dob = member[1].strip()          #2004
        email = last_name[0].lower() + middle_name[0].lower() + first_name.lower() + "@company.com"

        # Tạo ID
        member_id = first_name.upper() + dob[-2:]

        print()
        print("="*40)
        print(f"{'THẺ THÀNH VIÊN MỚI':>30}")
        print("="*40)
        print(f"Họ và tên     : {full_name}")
        print(f"Mã ID         : {member_id}")
        print(f"Email:        : {email}")
        print("="*40)

    # Chức năng 4:
    elif choice == 4:
        print("\nChương trình đã dừng!")
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")