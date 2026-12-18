# 2. Create a derived class from Student as EnggStudent with : 
  
#     a. Data   members as :
#       i. Branch 
#      ii. InternalMarks 
     
#     b. Add the following methods :
        
#       i. Parameterized constructor 
#      ii. Display 
#     iii. Accept 
#      iv. Override Method CalculateRank 
#       v. Override __str__ Method


class Student:
    def __init__(self, student_id, name, age, percentage):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.percentage = percentage

    def display(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Percentage: {self.percentage}")

    def accept(self):
        self.student_id = input("Enter Student ID: ")
        self.name = input("Enter Name: ")
        self.age = int(input("Enter Age: "))
        self.percentage = float(input("Enter Percentage: "))

    def calculate_rank(self):
        if self.percentage >= 90:
            return "A+"
        elif self.percentage >= 80:
            return "A"
        elif self.percentage >= 70:
            return "B"
        elif self.percentage >= 60:
            return "C"
        else:
            return "D"

    def __str__(self):
        return f"Student({self.student_id}, {self.name}, {self.age}, {self.percentage})"

class EnggStudent(Student):
    def __init__(self, student_id, name, age, percentage, branch, internal_marks):
        super().__init__(student_id, name, age, percentage)
        self.branch = branch
        self.internal_marks = internal_marks 

    def display(self):
        super().display()
        print(f"Branch: {self.branch}")
        print(f"Internal Marks: {self.internal_marks}")

    def accept(self):
        super().accept()
        self.branch = input("Enter Branch: ")
        self.internal_marks = float(input("Enter Internal Marks: "))

    def calculate_rank(self):
        total_score = self.percentage + self.internal_marks
        print(total_score)
        if total_score >= 180:
            return "A+"
        elif total_score >= 160:
            return "A"
        elif total_score >= 140:
            return "B"
        elif total_score >= 120:
            return "C"
        else:
            return "D"

    def __str__(self):
        return f"EnggStudent({self.student_id}, {self.name}, {self.age}, {self.percentage}, {self.branch}, {self.internal_marks})"


s1 = EnggStudent("102", "Anjana", 22, 88.0, "Computer Science", 85.0)
s1.display()
s1_rank = s1.calculate_rank()
print(f"Rank: {s1_rank}")  