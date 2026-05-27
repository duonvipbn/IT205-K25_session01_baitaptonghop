user_name = input("Nhap ten: ")
gender = input("Nhap gioi tinh: ")
date_birth = int(input("Nhap nam sinh: "))
phone_number = input("Nhap so dien thoai: ")
email = input("Nhap email: ")
symptoms = input("Nhap trieu chung ban dau: ")
cost = int(input("Nhap chi phi kham: "))
code = f"NV{date_birth}001"

print("\n---The Benh Nhan---")

information = f"""
Ma BN: {code}
Ten: {user_name}
Gioi tinh: {gender}
So dien thoai: {phone_number}
Email: {email}
Trieu chung: {symptoms}
Chi phi kham: {cost:,} VND
"""
print(information)      
 




