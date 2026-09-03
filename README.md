# Employee Management System

## Project Description

A Python command-line application for managing employee records in memory. It uses an object-oriented service layer and an interactive menu to add, display, update, and delete employees. Records are stored only while the application is running.

## Features

- Add employees with an ID, name, department, role, salary, and experience
- Display all employees
- Update employee information by employee ID
- Delete employees by employee ID
- Prevent duplicate employee IDs
- Report errors for missing employee IDs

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

## Technologies Used

- Python
- Object-oriented programming (OOP)
- pytest
- Git
- GitHub

## Validation and Error Handling

- Employee IDs must be positive integers.
- Salaries must be positive numbers.
- Experience must be a non-negative integer.
- Names, departments, and roles cannot be empty.
- Duplicate employee IDs are rejected.
- Missing employee IDs produce clear `ValueError` messages.
- The CLI catches invalid add and update input errors and returns to the menu without a traceback.

## Testing

Run the tests from the project root with:

```bash
python -m pytest tests -v
```

The current test suite contains 5 tests, and all 5 currently pass.

## How to Run

1. Open a terminal in the project directory:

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

4. Start the application:

	```bash
	python -m app.main
	```

## Example Usage

The application provides this interactive menu:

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

- Add persistent storage for employee records.
- Add automated tests for more CLI input scenarios.
- Add employee search functionality.
- Improve the command-line interface while keeping it easy to use.