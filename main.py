from student_management import StudentManagementSystem

sms = StudentManagementSystem()

while True:

    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Display Topper")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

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

    elif choice == '7':
        print("Thank You!")
        break

    else:
        print("Invalid choice. Please try again.")