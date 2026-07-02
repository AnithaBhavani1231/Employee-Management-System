# Employee Management System

A Python-based Employee Management System that performs CRUD (Create, Read, Update, Delete) operations using MySQL. The application provides a simple command-line interface for managing employee records.

---

## Features

- Add Employee
- View All Employees
- Search Employee
- Update Employee
- Delete Employee
- Input Validation
- MySQL Database Integration

---

## Technologies Used

- Python 3
- MySQL
- mysql-connector-python
- Git & GitHub

---

## Project Structure

```
Employee-Management-System/
│
├── database.py
├── employee.py
├── main.py
├── validation.py
├── requirements.txt
├── LICENSE
├── README.md
└── sql/
    └── employee_db.sql
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/AnithaBhavani1231/Employee-Management-System.git
```

### Navigate to the project

```bash
cd Employee-Management-System
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Import the database

Import the SQL file located in:

```
sql/employee_db.sql
```

using MySQL Workbench or the MySQL command line.

### Run the application

```bash
python main.py
```

---

## Sample Menu

```
===== Employee Management System =====

1. Add Employee
2. View Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Exit
```

---

## Future Improvements

- Desktop GUI using Tkinter
- Export employee data to Excel
- Authentication (Admin Login)
- Employee Photo Support

---

## Author

**Anitha Bhavani**

GitHub:
https://github.com/AnithaBhavani1231

---

## License

This project is licensed under the MIT License.