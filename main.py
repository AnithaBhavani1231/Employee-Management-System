from employee import Employee

employee = Employee()

while True:

    print("\n====== Employee Management System ======")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        employee.add_employee()

    elif choice == "2":
        employee.view_employees()

    elif choice == "3":
        employee.search_employee()

    elif choice == "4":
        employee.update_employee()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")