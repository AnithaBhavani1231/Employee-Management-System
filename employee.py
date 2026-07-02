from database import connect_db
from validation import *


class Employee:

    # -------------------- Add Employee --------------------
    def add_employee(self):
        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        print("\n===== Add Employee =====")

        while True:
            first_name = input("First Name: ")
            if validate_name(first_name):
                break
            print("❌ Invalid first name.")

        while True:
            last_name = input("Last Name: ")
            if validate_name(last_name):
                break
            print("❌ Invalid last name.")

        department = input("Department: ")
        designation = input("Designation: ")

        while True:
            salary = input("Salary: ")
            if validate_salary(salary):
                salary = float(salary)
                break
            print("❌ Invalid salary.")

        while True:
            email = input("Email: ")
            if validate_email(email):
                break
            print("❌ Invalid email.")

        while True:
            phone = input("Phone: ")
            if validate_phone(phone):
                break
            print("❌ Phone number must contain exactly 10 digits.")

        joining_date = input("Joining Date (YYYY-MM-DD): ")

        query = """
        INSERT INTO employees
        (first_name, last_name, department, designation, salary, email, phone, joining_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            first_name,
            last_name,
            department,
            designation,
            salary,
            email,
            phone,
            joining_date
        )

        cursor.execute(query, values)
        connection.commit()

        print("\n✅ Employee Added Successfully!")

        cursor.close()
        connection.close()

    # -------------------- View Employees --------------------
    def view_employees(self):
        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        print("\n========== Employee List ==========")

        if not employees:
            print("No employees found.")
        else:
            for emp in employees:
                print("----------------------------------------")
                print(f"Employee ID : {emp[0]}")
                print(f"First Name  : {emp[1]}")
                print(f"Last Name   : {emp[2]}")
                print(f"Department  : {emp[3]}")
                print(f"Designation : {emp[4]}")
                print(f"Salary      : {emp[5]}")
                print(f"Email       : {emp[6]}")
                print(f"Phone       : {emp[7]}")
                print(f"Joining Date: {emp[8]}")

        cursor.close()
        connection.close()

    # -------------------- Search Employee --------------------
    def search_employee(self):
        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        employee_id = int(input("\nEnter Employee ID: "))

        cursor.execute(
            "SELECT * FROM employees WHERE employee_id=%s",
            (employee_id,)
        )

        employee = cursor.fetchone()

        if employee:
            print("\n===== Employee Details =====")
            print(f"Employee ID : {employee[0]}")
            print(f"First Name  : {employee[1]}")
            print(f"Last Name   : {employee[2]}")
            print(f"Department  : {employee[3]}")
            print(f"Designation : {employee[4]}")
            print(f"Salary      : {employee[5]}")
            print(f"Email       : {employee[6]}")
            print(f"Phone       : {employee[7]}")
            print(f"Joining Date: {employee[8]}")
        else:
            print("❌ Employee not found!")

        cursor.close()
        connection.close()

    # -------------------- Update Employee --------------------
    def update_employee(self):
        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        employee_id = int(input("\nEnter Employee ID to Update: "))

        cursor.execute(
            "SELECT * FROM employees WHERE employee_id=%s",
            (employee_id,)
        )

        employee = cursor.fetchone()

        if employee is None:
            print("❌ Employee not found!")
            cursor.close()
            connection.close()
            return

        print("\nEnter New Details")

        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        department = input("Department: ")
        designation = input("Designation: ")
        salary = float(input("Salary: "))
        email = input("Email: ")
        phone = input("Phone: ")
        joining_date = input("Joining Date (YYYY-MM-DD): ")

        query = """
        UPDATE employees
        SET first_name=%s,
            last_name=%s,
            department=%s,
            designation=%s,
            salary=%s,
            email=%s,
            phone=%s,
            joining_date=%s
        WHERE employee_id=%s
        """

        values = (
            first_name,
            last_name,
            department,
            designation,
            salary,
            email,
            phone,
            joining_date,
            employee_id
        )

        cursor.execute(query, values)
        connection.commit()

        print("✅ Employee Updated Successfully!")

        cursor.close()
        connection.close()

    # -------------------- Delete Employee --------------------
    def delete_employee(self):
        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        employee_id = int(input("\nEnter Employee ID to Delete: "))

        cursor.execute(
            "SELECT * FROM employees WHERE employee_id=%s",
            (employee_id,)
        )

        employee = cursor.fetchone()

        if employee is None:
            print("❌ Employee not found!")
        else:
            cursor.execute(
                "DELETE FROM employees WHERE employee_id=%s",
                (employee_id,)
            )

            connection.commit()
            print("✅ Employee Deleted Successfully!")

        cursor.close()
        connection.close()