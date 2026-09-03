# Employee Management System

A Python command-line application for managing employee records in memory. The system supports adding, displaying, updating, and deleting employees through an interactive menu.

## Features

- Add employees with an ID, name, department, role, salary, and experience
- Display all employees
- Update employee information by employee ID
- Delete employees by employee ID
- Prevent duplicate employee IDs
- Report errors when an employee ID does not exist

## Technologies Used

- Python
- pytest

## Project Structure

```text
employee_management-system/
├── app/
│   ├── main.py
│   ├── models/
│   │   └── employee.py
│   └── services/
│       └── employee_service.py
├── tests/
│   ├── test_employee.py
│   └── test_employee_services.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup and Installation

1. Clone the repository and open a terminal in the project directory:

	```bash
	cd employee_management-system
	```

2. Create and activate a virtual environment:

	**Windows PowerShell**

	```powershell
	python -m venv .venv
	.\.venv\Scripts\Activate.ps1
	```

	**macOS/Linux**

	```bash
	python3 -m venv .venv
	source .venv/bin/activate
	```

3. Install pytest:

	```bash
	python -m pip install pytest
	```

## Run the Application

From the project root, run:

```bash
python -m app.main
```

The application opens an interactive menu. Employee records are stored only while the application is running.

## Run the Tests

From the project root, run:

```bash
python -m pytest tests -v
```

## Example CLI Usage

The following is an example interaction with the menu:

```text
===== Employee Management System =====
1. Add Employee
2. Display Employees
3. Update Employee
4. Delete Employee
5. Exit
Enter your choice: 1
Enter employee ID: 101
Enter name: Rahul
Enter department: IT
Enter role: Developer
Enter salary: 50000
Enter experience: 2
Employee added successfully.

Enter your choice: 2
Employee ID: 101
Name: Rahul
Department: IT
Role: Developer
Salary: 50000.0
Experience: 2
```

## Future Improvements

- Add persistent storage for employee records
- Add input validation for menu values and employee fields
- Expand automated test coverage for update, delete, and error cases
- Add employee search functionality
- Improve the command-line interface