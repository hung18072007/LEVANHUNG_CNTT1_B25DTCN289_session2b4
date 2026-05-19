""" 
1. Phân tích Input/Output
Biến đầu vào :
age: Tuổi của bệnh nhân (Kiểu số nguyên - int).
sbp: Huyết áp tâm thu (Kiểu số nguyên - int).
blood_sugar: Đường huyết (Kiểu số nguyên - int).
Đầu ra mong đợi :
Nếu đạt tất cả tiêu chí: Xuất kết luận "ĐỦ ĐIỀU KIỆN PHẪU THUẬT".
Nếu trượt bất kỳ tiêu chí nào: Xuất kết luận "TỪ CHỐI PHẪU THUẬT".
"""
age = int(input("Tuổi của bệnh nhân"))
Systolic_Blood_Pressure = int(input("Huyết áp tâm thu"))
blood_sugar = int(input("Đường huyết"))


if age < 0 or sbp < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
    exit()


if age >= 75:
    print("TỪ CHỐI PHẪU THUẬT (Lý do: Tuổi từ 75 trở lên)")
elif Systolic_Blood_Pressure < 90 or Systolic_Blood_Pressure > 140:
    print("TỪ CHỐI PHẪU THUẬT (Lý do: Huyết áp tâm thu ngoài vùng an toàn 90-140)")
elif blood_sugar >= 150:
    print("TỪ CHỐI PHẪU THUẬT (Lý do: Đường huyết từ 150 trở lên)")
else:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")