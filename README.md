# Employee Management System

A Python-based Employee Management System built using **Python, SQLite and Streamlit**. The application allows users to manage employee records, perform workforce analytics and export employee data to CSV.

It provides two interfaces: a Command-Line Interface (CLI) and a Streamlit web application.

## Features

### Employee Management
- Add new employees
- Display all employees
- Search employees by ID
- Update employee information
- Delete employee records
- Validate employee inputs
- Normalize employee text fields

### Employee Analytics
- Total number of employees
- Average salary
- Highest salary
- Lowest salary

### Department Analytics
- Employee count per department
- Average salary per department
- Department-wise analytics and charts

### Data Management
- SQLite database persistence
- Employee experience stored in months
- Experience displayed in years and months
- Export employee records to CSV
- CSV export includes both numerical and readable experience formats

### Testing
- Automated testing using pytest
- Employee validation tests
- Database and service tests
- CSV export tests
- Error-handling and reliability tests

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
employee_management-system/
|
|-- app/
|   |-- models/
|   |   |-- employee.py
|   |
|   |-- services/
|   |   |-- employee_service.py
|   |
|   |-- database.py
|   |-- main.py
|   |-- web_app.py
|
|-- tests/
|   |-- test_employee.py
|   |-- test_employee_services.py
|
|-- data/                 # Generated at runtime
|   |-- employee_management.db
|   |-- exports/
|       |-- employees.csv
|
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Nachiket2014/employee_management-system.git
```

### 2. Navigate to the Project Directory

```bash
cd employee_management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

The application provides two interfaces.

### 1. Command-Line Interface (CLI)

Run:

```bash
python -m app.main
```

The CLI allows users to add, display, search, update and delete employee records, view analytics and export employee data.

### 2. Streamlit Web Application

Run:

```bash
streamlit run app/web_app.py
```

The Streamlit application provides:

- Employee management pages
- Employee dashboard
- Department analytics
- Data visualization and charts
- CSV export and download

## Running Tests

The project uses pytest for automated testing.

Run the following command from the project root directory:

```bash
python -m pytest -v
```

The test suite covers employee validation, database operations, employee services, analytics, CSV export and error handling.

## Database

The application uses SQLite to store employee records persistently.

Employee information includes:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience

Employee experience is stored internally in months and displayed in a readable years-and-months format.

The database is generated locally when the application initializes. Database files are excluded from Git tracking.

## CSV Export

Employee records can be exported to CSV format through both the CLI and Streamlit interface.

The exported CSV includes:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience (Months)
- Experience (Readable)

The exported data can be opened in spreadsheet applications or used for further data analysis.

## Future Improvements

- NumPy integration
- Pandas integration
- Advanced employee data analysis
- Improved data visualization
- Excel export
- Additional analytical features

## Author

Developed as a Computer Engineering project to practise Python programming, object-oriented programming, SQL database management, data analytics and software testing.