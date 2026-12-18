# 4.Create a class College which has collection of students.
#   Add the following methods : 

#      a. Parameteried constructor for number of students. 
#      b. AddStudent 
#      c. GetStudent 
#      d. RemoveStudent 
#      e. Override __str__ Method 

class College:

    def __init__(self, num_students):
        self.students = []
        self.num_students = num_students

    def AddStudent(self, student):
        if len(self.students) < self.num_students:
            self.students.append(student)
        else:
            print("Cannot add more students. College is full.")

    def GetStudent(self, rollno):
        for student in self.students:
            if student[0] == rollno:
                return student
        return None

    def RemoveStudent(self, rollno):
        student = self.GetStudent(rollno)
        if student:
            self.students.remove(student)
            print(f"Student with roll number {rollno} removed.")
        else:
            print(f"Student with roll number {rollno} not found.")

    def __str__(self):
        return "\n".join(str(student) for student in self.students)
    
college = College(3)
college.AddStudent((1, "Rohan", 80, "Cardiology", 70))
college.AddStudent((2, "Ram", 65, "Neurology", 60))
college.AddStudent((3, "Ravan", 90, "Orthopedics", 80))
college.AddStudent((4, "Ravindra", 75, "Pediatrics", 85))

college.RemoveStudent(3)
