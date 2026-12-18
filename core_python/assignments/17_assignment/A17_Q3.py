# 3. Create a class MedicalStudent inherited from Student with following : 

#    a.
#        i. Data members : Specialization 
#       ii. MarksOfInternship

#    b. Add the following methods :
#        i. Parameterized constructor
#       ii. Display
#      iii. Accept
#      iv. Override Method CalculateRank
#       v. Override __str__ Method



class Student:

    def __init__(self, rollno, name, marks):
        self.rollno = rollno
        self.name = name
        self.marks = marks

    def CalculateRank(self):
        if self.marks >= 75:
            return "Excellent"
        elif self.marks >= 60:
            return "Good"
        elif self.marks >= 30:
            return "Pass"
        else:
            return "Fail"


    def __str__(self):
        return f"{self.rollno}, {self.name}, {self.marks}"


class MedicalStudent(Student):

    def __init__(self, rollno, name, marks, specialization, internship_marks):
        super().__init__(rollno, name, marks)
        self.specialization = specialization
        self.MarksOfInternship = internship_marks

    def Accept(self):
        self.specialization = input("Enter Specialization: ")
        self.MarksOfInternship = int(input("Enter Internship Marks: "))

    def Display(self):
        print("Roll No:", self.rollno)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Specialization:", self.specialization)
        print("Internship Marks:", self.MarksOfInternship)


    def CalculateRank(self):
        total = self.marks + self.MarksOfInternship

        if total >= 150:
            return "Distinction"
        elif total >= 120:
            return "First Class"
        else:
            return "Pass"


    def __str__(self):
        return f"{self.rollno}, {self.name}, {self.specialization}"



s1 = MedicalStudent(101, "Rohit", 80, "Cardiology", 75)

s1.Display()

print("Rank:", s1.CalculateRank())
print("Student Details:", s1)
