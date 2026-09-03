# Employee Management System

A simple Python-based Employee Management System that demonstrates
Object-Oriented Programming, service-layer design, validation, testing,
and Git/GitHub version control.

## Features

- Add employees
- Prevent duplicate employee IDs
- Display all employees
- Update employee information
- Delete employees
- Handle errors for non-existing employees
- Basic test/demo scripts
- Git version control with GitHub

## Employee Information

Each employee contains:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience

## Project Structure

employee_management-system/
│
├── app/
│   ├── models/
│   │   └── employee.py
│   │
│   └── services/
│       └── employee_service.py
│
├── tests/
│   ├── test_employee.py
│   └── test_employee_services.py
│
├── data/
│
├── .gitignore
├── README.md
└── requirements.txt

## Technologies Used

- Python
- Object-Oriented Programming
- Type Hints
- Exception Handling
- Testing
- Git
- GitHub

## How It Works

The `Employee` class represents an employee and stores their
information.

The `EmployeeService` class manages employees and provides operations
such as:

```text
add_employee()
get_all_employees()
display_employees()
update_employee()
delete_employee()