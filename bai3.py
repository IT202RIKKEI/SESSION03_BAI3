# python -m venv .venv

# khỏi tạo lặp từ 1 -> 3
for current_employee in range(1,4):
    # input cho mã nhân viên
    while True:
        
        employee_id = input("nhập vào mã nhân viên: ")
        
        if not employee_id.strip():
            print("ID không được để trống. Vui lòng nhập lại!")
            continue
        break

    # input cho tên sinh viên
    while True:
        
        employee_name = input("nhập vào tên nhân viên: ")
        
        if not employee_name.strip():
            print("tên không được để trống. Vui lòng nhập lại!")
            continue
        
        break

    # input cho phòng ban
    while True:
        
        employee_dept = input("nhập vào phòng ban: ")
        
        if not employee_dept.strip():
            print("tên không được để trống. Vui lòng nhập lại!")
            continue
        
        break
    
    # ok hết r thì in
    print("\n===== THÔNG TIN NHÂN VIÊN =====")
    print("Mã nhân viên:", employee_id)
    print("Tên nhân viên:", employee_name)
    print("Phòng ban:", employee_dept)
    print("===============================\n")