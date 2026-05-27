while True:
    num_staff = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if num_staff <= 0:
        print("Số lượng nhân sự phải là một số nguyên lớn hơn 0. Vui lòng nhập lại!")
    else:
        print(f"Ghi nhận thành công: Có {num_staff} nhân sự mới trong tháng này.")
        break
