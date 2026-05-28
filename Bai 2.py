branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

result = ""
for branch in range(1, branch_count + 1):
    total_students = 0
    print(f"\nChi nhánh {branch}")
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    result += f"Chi nhánh {branch}: {total_students} học viên\n"
    
print("=== Kết quả ===")
print(result)


# Lí do code sai vì theo logic thì khi khai báo total_students bên ngoài thì ở 
# mỗi vòng lặp thì biến đó được cộng dồn nhưng vì không trong vòng lặp ngoài nên 
# biến không được khai báo lại giá trị 0 nên hệ thống cứ vậy mà cộng dồn khiến 
# kết quả chi nhánh 2 và 3 bị cộng dồn gây sai lệch