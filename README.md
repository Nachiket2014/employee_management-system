# Employee Management System

A simple Python-based Employee Management System that performs basic CRUD operations using Object-Oriented Programming.

## Features

- Add Employee
- Display Employees
- Update Employee
- Delete Employee
- Handle duplicate employee IDs
- Handle non-existing employees
- Validate employee IDs, names, departments, roles, salaries, and experience
- Persist employee records in SQLite
- Interactive command-line menu

## Project Structure

```text
employee_management-system/
│
├── app/
│   ├── models/
│   │   └── employee.py
│   │
│   ├── services/
│   │   └── employee_service.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_employee.py
│   └── test_employee_services.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies Used

- Python
- Object-oriented programming (OOP)
- SQLite
- pytest
- Git

## Validation and Error Handling

- Employee IDs must be positive integers.
- Salaries must be positive numbers.
- Experience must be a non-negative integer.
- Names, departments, and roles cannot be empty.
- Duplicate employee IDs are rejected.
- Missing employee IDs produce clear `ValueError` messages.

## Testing

Run the tests from the project root with:

```bash
python -m pytest tests -v
```

The test suite covers model validation, database-backed CRUD operations, employee search, duplicate IDs, missing IDs, updates, deletes, and employee counts.

## How to Run

```bash
python -m app.main
```

The application stores records in `data/employee_management.db`.