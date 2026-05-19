from datetime import datetime
full_name = input("nhập tên bệnh nhân: ").strip()
date_of_brith = int(input("nhập năm sinh: "))
days_sick = int(input("Số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể: "))
expense = float(input("nhập chi phí khám: "))
if not full_name:
    print("không để tên trống")
elif date_of_brith < 1900 or date_of_brith > datetime.now().year:
    print("Năm sinh không hợp lệ")
elif days_sick < 0:
    print("số ngày bị bệnh không hợp lệ")
elif temperature < 30 or temperature > 50:    
    print("Nhiệt độ không hợp lệ")
elif expense < 0:
    print("Chi phí khám không hợp lệ")
else:
    year_old = datetime.now().year - date_of_brith
    surcharge = expense * 0.1
    total_cost = expense + surcharge
    if temperature > 38 and days_sick > 3:
        log = "Nguy hiểm"
    elif temperature > 38:
        log = "Sốt cao"
    elif temperature > 37.5:
        log = "Sốt nhẹ"
    else:
        log = "bình thường"
    if log == "Nguy hiểm":
        if year_old > 60:
            Nested ="Cấp cứu"
        else:
            Nested ="Ưu tiên cao"
    else:
        Nested = "Bình thường"
    if total_cost  > 500000 :
        log_total_cost = "cao"
    else:
        log_total_cost = "thấp"
    print("\n----- kết quả -----")
    print(f"Tên {full_name}")
    print(f"Tuổi:{year_old} ")
    print(f"Nhiệt độ: {temperature}")
    print(f"Số ngày bệnh: {days_sick}")
    print(f"tình trạng:{log}")
    print(f"Mức độ ưu tiên: {Nested}")
    print(f"Tổng chi phí: {total_cost}")
    print(f"mức chi phí: {log_total_cost}")