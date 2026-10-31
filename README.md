# Employee Management System

A Python-based Employee Management System that manages employee records using SQLite database persistence. It provides both a Command-Line Interface (CLI) and a Streamlit web interface for managing employee information and viewing workforce analytics.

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
  - Employee details
  - Experience in months
  - Experience in readable format
- SQLite database persistence
- Input validation and text normalization
- Automated testing with pytest

## Technologies Used

- Python
- SQLite
- SQL
- Streamlit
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
│   ├── main.py
│   └── web_app.py
│
├── data/
│   ├── employee_management.db
│   └── exports/
│       └── employees.csv
│
├── tests/
│   ├── test_employee.py
│   └── test_employee_services.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Nachiket2014/employee_management-system.git
```

### 2. Navigate to the Project Folder

```bash
cd employee-management-system
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

The project provides two ways to use the Employee Management System.

### 1. Command-Line Interface (CLI)

Run the following command:

```bash
python -m app.main
```

The CLI allows users to add, display, update, delete, and search employee records, view analytics, and export employee data to CSV.

### 2. Web Interface (Streamlit)

Run the following command:

```bash
streamlit run app/web_app.py
```

The Streamlit interface provides a dashboard, employee management features, department analytics with charts, and CSV download functionality.

## Running Tests

The project uses pytest for automated testing.

Run the following command from the project root directory:

```bash
python -m pytest -v
```

The test suite covers employee validation, employee services, database operations, text normalization, and CSV export.

## Database

The project uses SQLite to store employee records persistently.

Employee information includes:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience

Experience is stored internally in months and can also be displayed in a readable years-and-months format.

## CSV Export

The system allows employee records to be exported into a CSV file.

The exported file includes:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience (Months)
- Experience (Readable)

The CSV file can be used for further analysis with spreadsheet and data analysis tools.

## Future Improvements

- NumPy and Pandas integration for employee data analysis
- Advanced data analysis and visualization
- Excel export
- Additional reporting and analytics features

## Author

Developed as a Python project to practise object-oriented programming, SQL database operations, data management, and software testing.