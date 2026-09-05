# Employee Management System

A Python-based Employee Management System that manages employee records using SQLite database persistence.

## Features

- Add Employee
- Display Employees
- Update Employee
- Delete Employee
- Search Employee
- Employee Analytics
  - Total employees
  - Average salary
  - Highest salary
  - Lowest salary
- Department Analytics
  - Employee count per department
  - Average salary per department
- Export Employees to CSV
- SQLite database persistence
- Automated testing with pytest

## Technologies Used

- Python
- SQLite
- SQL
- pytest
- Git
- GitHub

## Project Structure

```text
employee-management-system/

│
├── app/
│   ├── models/
│   │   └── employee.py
│   ├── services/
│   │   └── employee_service.py
│   ├── database.py
│   └── main.py
│
├── data/
│   └── employee_management.db
│
├── tests/
│   ├── test_employee.py
│   └── test_employee_services.py
│
├── .gitignore
├── README.md
└── requirements.txt