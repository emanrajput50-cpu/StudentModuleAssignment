from student_module import Student, GraduateStudent

# Create Student object
s1 = Student("Ali", 20, "S101", "Computer Science", 85)

print("----- Student Details -----")
s1.display_student()

print()

# Create GraduateStudent object
g1 = GraduateStudent(
    "Sara",
    25,
    "G201",
    "Artificial Intelligence",
    90,
    "Machine Learning"
)

print("----- Graduate Student Details -----")
g1.display_research()