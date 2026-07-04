from student_management import StudentManagementSystem
from database import create_database

create_database()

sms = StudentManagementSystem()

while True:

    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Display Topper")
    print("7. Display Report")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == '1':
        sms.add_student()

    elif choice == '2':
        sms.view_students()

    elif choice == '3':
        sms.search_student()   
    
    elif choice == '4':
        sms.update_marks()
    
    elif choice == '5':
        sms.delete_student()

    elif choice == '6':
        sms.display_topper()

    elif choice == "7":
        sms.show_report()


    elif choice == "8":
        print("Thank you for using Student Management System")
        break