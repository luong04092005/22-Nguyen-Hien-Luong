# student_manager.py

# Danh sách để lưu thông tin các sinh viên.
# Mỗi sinh viên là một dictionary.
student_list = []

def add_student(name, year_of_birth, address):
     """
### VIẾT CODE CỦA BẠN VÀO ĐÂY ###
student = {
    "name": name,
    "year_of_birth": year_of_birth,
    "address": address
}
student_list.append(student)
print(f"Da them sinh vien {name} thanh cong.")
### VIẾT CODE CỦA BẠN VÀO ĐÂY ###
print("--- DANH SACH SINH VIEN ---")
if not student_list:
    print("Danh sach trong.")
else:
    for student in student_list:
    print(f" - Ten: {student['name']}, Nam sinh: {student['year_of_birth']}, Dia chi: {student['address']}")

### VIẾT CODE CỦA BẠN VÀO ĐÂY ###
print("--- KET QUA TIM KIEM ---")
found_list = []
for student in student_list:
    if search_name.lower() in student['name'].lower():
        found_list.append(student)

if not found_list:
    print("Khong tim thay sinh vien nao.")
else:
    for student in found_list:
        print(f" - Ten: {student['name']}, Nam sinh: {student['year_of_birth']}, Dia chi: {student['address']}")