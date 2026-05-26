age = int(input("Nhập tuổi của bệnh nhân:"))
systolic_blood_pressure= int(input("Nhập huyết áp tâm thu của bệnh nhân:"))
blood_sugar= int(input("Nhập đường huyết của bệnh nhân:"))
is_valid = True
if age >0 and age < 75:
    is_valid = True
else:
    print("Dữ liệu nhập vào không hợp lệ")
    is_valid = False

if systolic_blood_pressure > 140 :
    is_valid = False
elif systolic_blood_pressure <=140 and systolic_blood_pressure >=90:
    is_valid = True
elif systolic_blood_pressure <90 and systolic_blood_pressure >0 :
    is_valid = False
else:
    print("Dữ liệu nhập vào không hợp lệ")
    is_valid = False


if blood_sugar > 150 :
    is_valid = False
elif blood_sugar < 150 and blood_sugar > 0:
    is_valid = True
else:
    print("Dữ liệu nhập vào không hợp lệ")
    is_valid = False


if is_valid == True :
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    print("Từ chối phẫu thuật")
