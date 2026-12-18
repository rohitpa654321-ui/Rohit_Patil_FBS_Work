# 1. Create a class Student with following:
    
#    a.  data members :   
#            i. StudentId 
#            ii. Name
#            iii. Age
#            iv. Percentage

#    b. Add the following methods : 
#           i. Parameterized constructor 
#           ii. Display
#           iii. Accept 
#           iv. Method CalculateRank 
#           v. Override __str__ Method 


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
    
student1 = Student("101", "Rohan", 23, 85.5)
student1.display()
class_rank = student1.calculate_rank()
print(f"Rank: {class_rank}")
    
student2 = Student("", "", 0, 0.0)
student2.accept()
student2.display()
student2_rank = student2.calculate_rank()
print(f"Rank: {student2_rank}")

print(f"String Representation: {student1}")