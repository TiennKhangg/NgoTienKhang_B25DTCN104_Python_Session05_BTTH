while True:
    try:
        employees_number = int(input("Nhập số lượng nhân viên :"))
        if employees_number < 0 :
            print("Số nhân viên lớn hơn 0")       
        else:
            break 
    except:
        print("Số lượng không hợp lệ")
for i in range (1, employees_number + 1):
    name = input("Nhập tên nhân viên:   ")
    work = int(input("Nhập số ngày làm: "))
    if(work >= 18):
        status = "Làm việc chăm chỉ"
    elif work < 10:
        status = "Làm việc ít"
    else:
        status = "Làm việc bình thường"
    print(f"{name} :", end = "")
    for j in range (1, work + 1):
        print("*", end ="")
    print("")
    print(status)