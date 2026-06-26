from student import Student

class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        n = int(input("How many students do you want to add? "))
        for i in range(n):
            print(f"\nEnter Details for Student {i+ 1}:")
            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            marks = float(input("Enter student marks: "))
            student = Student(student_id, name, age, marks)
            self.students.append(student)

        print(f"\n{n} students added successfully!")

    def view_students(self):

        if len(self.students) == 0:
            print("No students found.")
        else:
            print("\n----- Student List -----")
            for student in self.students:
                student.display()

    def search_student(self):
        student_id = input("Enter student ID to search: ")
        for student in self.students:
            if student.student_id == student_id:
                print("\n----- Student Found -----")
                student.display()
                return
        print("Student not found.")

    def update_marks(self):
        student_id = int(input("Enter student ID to update marks: "))

        for student in self.students:
            if student in self.students:
                new_marks = float(input("Enter new marks: "))
                student.marks = new_marks
                print("Marks updated successfully!")
                return


    def delete_student(self):
        student_id = input("Enter student ID to delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found.") 

    def display_topper(self):

        if len(self.students) == 0:
            print("No students found.")

        else:
            topper = self.students[0]

            for student in self.students:

                if student.marks > topper.marks:
                    topper = student

            print("\n----- Topper Student -----")
            topper.display()