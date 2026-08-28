
name = input("Enter Student Name")
num_Subjects = int (input("Enter number of subjects:"))
total_grade_points = 0
for i in range(num_Subjects):
    grade_point = float(input(f"enter grade point for subjects {i+1}:v"))
    total_grade_points += grade_point
cgpa = total_grade_points / num_Subjects

print("\n--- Student Result --- ")
print("Student Name:", name)
print("CGPA:", round(cgpa,2))