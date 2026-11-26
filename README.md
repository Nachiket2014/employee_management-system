# Employee Management System

A Python-based Employee Management System built using **Python, SQLite, and Streamlit**. The application allows users to manage employee records, perform workforce analytics, and export employee data for further analysis.

It provides two interfaces: a Command-Line Interface (CLI) and a Streamlit web application, along with an interactive Power BI dashboard for employee and department analytics.

## Features

### 1. Employee Management
- Add new employees
- Display all employees
- Search employees by ID
- Update employee information
- Delete employee records
- Validate employee inputs
- Normalize employee text fields

### 2. Employee Analytics
- Total number of employees
- Average salary
- Highest salary
- Lowest salary
- Workforce analytics

### 3. Department Analytics
- Employee count per department
- Average salary per department
- Department-wise analytics and charts

### 4. Data Management
- SQLite database persistence
- Employee experience stored in months
- Experience displayed in years and months
- Export employee records to CSV
- Export employee analytics to Excel
- CSV export includes numerical and readable experience formats

### 5. Power BI Dashboard

An interactive, two-page dashboard built using Microsoft Power BI.

**Page 1 – Employee Overview & Department Performance**
- Total employees
- Average salary
- Total departments
- Average experience
- Department and salary analysis
- Interactive slicers

**Page 2 – Detailed Employee Analytics & Workforce Insights**
- Salary vs Experience analysis
- Salary category distribution
- Experience category distribution
- Department-wise experience analysis
- Department-wise salary analysis
- Employee details table

Both pages use synchronized slicers for interactive filtering.

### 6. Testing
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
- Pandas
- Microsoft Power BI
- Microsoft Excel
- pytest
- Git
- GitHub

## Power BI Dashboard Screenshots

### Page 1 – Employee Overview & Department Performance

![Employee Overview Dashboard](docs/powerbi-page1-overview.png)

### Page 2 – Detailed Employee Analytics & Workforce Insights

![Detailed Employee Analytics Dashboard](docs/powerbi-page2-analytics.png)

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
|-- data/
|   |-- employee_management.db
|   |-- exports/
|       |-- employees.csv
|       |-- employee_analytics.xlsx
|
|-- docs/
|   |-- powerbi-page1-overview.png
|   |-- powerbi-page2-analytics.png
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

Activate the virtual environment on Windows:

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

The CLI allows users to add, display, search, update, and delete employee records, view analytics, and export employee data.

### 2. Streamlit Web Application

Run:

```bash
streamlit run app/web_app.py
```

The Streamlit application provides:

- Employee management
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

The test suite covers employee validation, database operations, employee services, analytics, CSV export, and error handling.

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

## Data Export

Employee records can be exported through the application.

### CSV Export

The exported CSV includes:

- Employee ID
- Name
- Department
- Role
- Salary
- Experience (Months)
- Experience (Readable)

### Excel Export

Employee analytics are also exported to an Excel workbook for further analysis and reporting.

## Author

Developed as a Computer Engineering project to practise Python programming, object-oriented programming, SQL database management, data analytics, data visualization, and software testing.
<img width="1330" height="746" alt="powerbi-page1-overview png" src="https://github.com/user-attachments/assets/88392f1e-4bdf-47e3-ac8d-17ee5ccf524c" />
