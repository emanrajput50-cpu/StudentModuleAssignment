# Base Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Derived Class
class Student(Person):
    def __init__(self, name, age, student_id, course, marks):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display_student(self):
        self.display_info()
        print("Student ID:", self.student_id)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


# Derived Class
class GraduateStudent(Student):
    def __init__(self, name, age, student_id, course, marks, research_topic):
        super().__init__(name, age, student_id, course, marks)
        self.research_topic = research_topic

    def display_research(self):
        self.display_student()
        print("Research Topic:", self.research_topic)