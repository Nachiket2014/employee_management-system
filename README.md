# Employee Management System

A Python-based Employee Management System built using **SQLite, Streamlit, and Pandas**. The project helps manage employee records, analyze workforce data, and generate useful reports through an interactive application and Power BI dashboard.

## Project Overview

The Employee Management System provides employee record management, department-wise analytics, data export functionality, and workforce insights.

### Key Features

- **Employee Management:** Add, view, update, and delete employee records.
- **Employee Analytics:** Analyze employee count, salary, and experience.
- **Department Analytics:** View department-wise employee distribution and performance.
- **Data Management:** Store employee information using SQLite.
- **Data Export:** Export employee records to CSV and Excel files.
- **Power BI Dashboard:** Interactive dashboard with employee and department insights.
- **Testing:** Automated tests using Pytest.

## Power BI Dashboard

The project includes a two-page interactive Power BI dashboard.

### Page 1 – Employee Overview & Department Performance

<img width="1330" height="746" alt="powerbi-page1-overview png" src="https://github.com/user-attachments/assets/746d4633-1c0f-4ea8-8047-72c2cc6fb5b5" />


### Page 2 – Detailed Employee Analytics & Workforce Insights

<img width="1326" height="746" alt="powerbi-page2-analytics png" src="https://github.com/user-attachments/assets/08c995c3-8f1f-4d63-b146-dec7acd66fd1" />


## Technologies Used

- Python
- SQLite
- Streamlit
- Pandas
- Power BI
- Excel
- Git and GitHub
- Pytest

## Project Structure

```text
employee_management-system/
│
├── app/
│   ├── main application files
│   └── analytics and management modules
│
├── data/
│   ├── database
│   └── exports/
│       ├── employees.csv
│       └── employee_analytics.xlsx
│
├── docs/
│   ├── powerbi-page1-overview.png
│   └── powerbi-page2-analytics.png
│
├── tests/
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

### 2. Open the Project Folder

```bash
cd employee_management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

To run the Streamlit application:

```bash
streamlit run app/streamlit_app.py
```

## Run Tests

To execute the automated tests:

```bash
pytest
```

## Data Export

The project supports exporting employee information and analytics into:

- CSV format
- Excel format

Exported files are stored in the `data/exports/` directory.

## Power BI Dashboard Highlights

- Total Employees
- Average Salary
- Total Departments
- Average Experience
- Department-wise Employee Distribution
- Salary Category Analysis
- Experience Category Analysis
- Salary vs Experience Analysis
- Detailed Employee Records
- Interactive Filters and Slicers

## Author

**Nachiket Tanaji Avhad**

Computer Engineering Student

GitHub: [Nachiket2014](https://github.com/Nachiket2014)
