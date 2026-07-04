from database import insert_student,fetch_students,search_student_db,update_student_marks,delete_student_db,get_topper,student_report

class StudentManagementSystem:
    def __init__(self):
        pass

    def add_student(self):

        n = int(input("How many students do you want to add? "))

        for i in range(n):

            print(f"\nEnter Details for Student {i+1}:")

            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            marks = float(input("Enter student marks: "))

            insert_student(name, age, marks)

        print(f"\n{n} students added successfully!")

    def view_students(self):

        students = fetch_students()

        if len(students) == 0:
            print("No students found.")

        else:
            print("\n----- Student List -----")

            for student in students:

                print("ID:", student[0])
                print("Name:", student[1])
                print("Age:", student[2])
                print("Marks:", student[3])
                print("-" * 30)

    def search_student(self):

        student_id = int(input("Enter student ID to search: "))

        student = search_student_db(student_id)

        if student:

            print("\nStudent Found")
            print("ID:",student[0])
            print("Name:",student[1])
            print("Age:",student[2])
            print("Marks:",student[3])
        else:
            print("Student not found.") 

    def update_marks(self):

        student_id = int(input("Enter student ID to update marks: "))

        new_marks = float(input("Enter new marks: "))

        updated = update_student_marks(
            student_id,
            new_marks
        )

        if updated:
            print("Marks updated successfully!")

        else:
            print("Student not found.")

    def delete_student(self):

        student_id = int(input("Enter student ID to delete: "))

        deleted = delete_student_db(student_id)

        if deleted:
            print("Student deleted successfully!")

        else:
            print("Student not found.")

    def display_topper(self):

        topper = get_topper()

        if topper:

            print("\n----- Topper Student -----")
            print("ID:", topper[0])
            print("Name:", topper[1])
            print("Age:", topper[2])
            print("Marks:", topper[3])

        else:

            print("No students found.")
    
    def show_report(self):

        report = student_report()

        print("\n----- Student Report -----")

        print("Total Students :", report[0])

        print("Average Marks  :", round(report[1],2))

        print("Highest Marks  :", report[2])

        print("Lowest Marks   :", report[3])