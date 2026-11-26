import csv

from app.models.employee import Employee
from app.services.employee_service import EmployeeService
import pytest


def test_search_existing_employee(tmp_path):
    """Test that searching for an existing employee returns the correct Employee."""
    test_service = EmployeeService(tmp_path / "test.db")
    test_employee = Employee(101, "John Doe", "IT", "Developer", 60000.0, 4)
    
    test_service.add_employee(test_employee)
    
    found_employee = test_service.search_employee(101)
    
    assert found_employee == test_employee
    assert found_employee.name == "John Doe"
    assert found_employee.employee_id == 101


def test_search_nonexisting_employee(tmp_path):
    """Test that searching for a non-existing employee raises ValueError."""
    test_service = EmployeeService(tmp_path / "test.db")
    test_employee = Employee(102, "Jane Smith", "HR", "Manager", 70000.0, 5)
    
    test_service.add_employee(test_employee)
    
    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        test_service.search_employee(999)


def test_get_employee_count(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee1 = Employee(201, "Alice", "IT", "Developer", 50000.0, 2)
    employee2 = Employee(202, "Bob", "HR", "Manager", 60000.0, 4)

    test_service.add_employee(employee1)
    test_service.add_employee(employee2)

    assert test_service.get_employee_count() == 2


def test_add_and_retrieve_employee(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")
    test_service.add_employee(Employee(101, "Rahul", "IT", "Developer", 50000.0, 2))

    employees = test_service.get_all_employees()

    assert len(employees) == 1
    assert employees[0].employee_id == 101
    assert employees[0].name == "Rahul"


def test_duplicate_employee_id(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")
    employee = Employee(101, "Rahul", "IT", "Developer", 50000.0, 2)
    test_service.add_employee(employee)

    with pytest.raises(ValueError, match="Employee with ID 101 already exists."):
        test_service.add_employee(employee)


def test_update_employee(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")
    test_service.add_employee(Employee(101, "Rahul", "IT", "Developer", 50000.0, 2))

    test_service.update_employee(101, "Amit", "HR", "Manager", 60000.0, 5)
    updated = test_service.search_employee(101)

    assert updated.name == "Amit"
    assert updated.department == "HR"
    assert updated.role == "Manager"
    assert updated.salary == 60000.0
    assert updated.experience == 5


def test_update_nonexisting_employee(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        test_service.update_employee(999, "Amit", "HR", "Manager", 60000.0, 5)


def test_delete_employee(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")
    test_service.add_employee(Employee(101, "Rahul", "IT", "Developer", 50000.0, 2))

    test_service.delete_employee(101)

    assert test_service.get_all_employees() == []


def test_delete_nonexisting_employee(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        test_service.delete_employee(999)

def test_get_analytics(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee1 = Employee(201, "Alice", "IT", "Developer", 50000.0, 2)
    employee2 = Employee(202, "Bob", "HR", "Manager", 60000.0, 4)

    test_service.add_employee(employee1)
    test_service.add_employee(employee2)

    analytics = test_service.get_analytics()

    assert analytics["total_employees"] == 2
    assert analytics["average_salary"] == 55000.0
    assert analytics["highest_salary"] == 60000.0
    assert analytics["lowest_salary"] == 50000.0

def test_get_analytics_empty_database(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    analytics = test_service.get_analytics()

    assert analytics["total_employees"] == 0
    assert analytics["average_salary"] == 0
    assert analytics["highest_salary"] == 0
    assert analytics["lowest_salary"] == 0

def test_get_salary_distribution(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee1 = Employee(301, "Alice", "IT", "Developer", 50000.0, 2)
    employee2 = Employee(302, "Bob", "IT", "Manager", 60000.0, 4)
    employee3 = Employee(303, "Charlie", "HR", "Executive", 45000.0, 3)

    test_service.add_employee(employee1)
    test_service.add_employee(employee2)
    test_service.add_employee(employee3)

    department_analytics = test_service.get_department_analytics()

    assert department_analytics == [
        {
            "department": "HR",
            "employee_count": 1,
            "average_salary": 45000.0,
        },
        {
            "department": "IT",
            "employee_count": 2,
            "average_salary": 55000.0,
        },
    ]

def test_export_employees_to_csv(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee1 = Employee(401, "Alice", "IT", "Developer", 50000.0, 24)
    employee2 = Employee(402, "Bob", "HR", "Manager", 60000.0, 48)

    test_service.add_employee(employee1)
    test_service.add_employee(employee2)

    csv_file = tmp_path / "employees.csv"

    result = test_service.export_employees_to_csv(csv_file)

    assert result == str(csv_file)
    assert csv_file.exists()

    with open(csv_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = list(reader)

    assert rows[0] == [
        "Employee ID",
        "Name",
        "Department",
        "Role",
        "Salary",
        "Experience (Months)",
        "Experience (Readable)",
    ]

    assert rows[1] == [
        "401", "Alice", "IT", "Developer",
        "50000.0", "24", "2 years"
    ]

    assert rows[2] == [
        "402", "Bob", "HR", "Manager",
        "60000.0", "48", "4 years"
    ]
    
def test_update_employee_normalizes_text(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee = Employee(
        101, "Nachiket", "IT", "Developer", 50000, 24
    )

    test_service.add_employee(employee)

    test_service.update_employee(
        101,
        "   Nachiket    Avhad   ",
        "   Data    Analytics   ",
        "   Data    Analyst   ",
        60000,
        30,
    )

    updated_employee = test_service.search_employee(101)

    assert updated_employee.name == "Nachiket Avhad"
    assert updated_employee.department == "Data Analytics"
    assert updated_employee.role == "Data Analyst"

@pytest.mark.parametrize("invalid_id", [0, -5, "abc", True])
def test_search_employee_invalid_id(tmp_path, invalid_id):
    test_service = EmployeeService(tmp_path / "test.db")

    with pytest.raises(ValueError, match="Employee ID must be a positive integer."):
        test_service.search_employee(invalid_id)

@pytest.mark.parametrize("invalid_id", [0, -5, "abc", True])
def test_delete_employee_invalid_id(tmp_path, invalid_id):
    test_service = EmployeeService(tmp_path / "test.db")

    with pytest.raises(ValueError, match="Employee ID must be a positive integer."):
        test_service.delete_employee(invalid_id)

def test_failed_update_keeps_employee_unchanged(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee = Employee(
        101, "Rahul", "IT", "Developer", 50000, 2
    )
    test_service.add_employee(employee)

    with pytest.raises(ValueError):
        test_service.update_employee(
            999, "Amit", "HR", "Manager", 60000, 5
        )

    unchanged_employee = test_service.search_employee(101)

    assert unchanged_employee == employee

def test_failed_delete_keeps_other_employees(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employee = Employee(
        101, "Rahul", "IT", "Developer", 50000, 2
    )
    test_service.add_employee(employee)

    with pytest.raises(ValueError):
        test_service.delete_employee(999)

    remaining_employee = test_service.search_employee(101)

    assert remaining_employee == employee

def test_get_department_analytics(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 25000, 2),
        Employee(102, "Amit", "IT", "Tester", 45000, 3),
        Employee(103, "Priya", "IT", "Manager", 80000, 5),
        Employee(104, "Sneha", "HR", "Executive", 120000, 6),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_salary_distribution()

    expected = [
        {
            "department": "HR",
            "salary_category": "Very High",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "salary_category": "Low",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "salary_category": "Medium",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "salary_category": "High",
            "employee_count": 1,
        },
    ]

    assert result == expected

def test_get_experience_distribution(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 25000, 6),
        Employee(102, "Amit", "IT", "Tester", 45000, 24),
        Employee(103, "Priya", "IT", "Manager", 80000, 48),
        Employee(104, "Sneha", "HR", "Executive", 120000, 72),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_experience_distribution()

    expected = [
        {
            "department": "HR",
            "experience_category": "Senior",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "experience_category": "Beginner",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "experience_category": "Intermediate",
            "employee_count": 1,
        },
        {
            "department": "IT",
            "experience_category": "Experienced",
            "employee_count": 1,
        },
    ]

    assert result == expected

def test_get_department_performance(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 50000, 24),
        Employee(102, "Amit", "IT", "Tester", 70000, 36),
        Employee(103, "Priya", "HR", "Manager", 60000, 48),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_department_performance()

    expected = [
        {
            "department": "HR",
            "employee_count": 1,
            "average_salary": 60000.0,
            "highest_salary": 60000.0,
            "lowest_salary": 60000.0,
            "average_experience": 48.0,
        },
        {
            "department": "IT",
            "employee_count": 2,
            "average_salary": 60000.0,
            "highest_salary": 70000.0,
            "lowest_salary": 50000.0,
            "average_experience": 30.0,
        },
    ]

    assert result == expected

def test_get_numpy_salary_analytics(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 30000, 2),
        Employee(102, "Amit", "HR", "Manager", 50000, 3),
        Employee(103, "Priya", "IT", "Analyst", 70000, 4),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_numpy_salary_analytics()

    assert result["total_salary"] == 150000.0
    assert result["average_salary"] == 50000.0
    assert result["median_salary"] == 50000.0
    assert result["highest_salary"] == 70000.0
    assert result["lowest_salary"] == 30000.0
    assert result["salary_std"] == pytest.approx(16329.9316, rel=1e-5)

def test_get_numpy_experience_analytics(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 30000, 12),
        Employee(102, "Amit", "HR", "Manager", 50000, 24),
        Employee(103, "Priya", "IT", "Analyst", 70000, 48),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_numpy_experience_analytics()

    assert result["average_experience"] == 28.0
    assert result["median_experience"] == 24.0
    assert result["highest_experience"] == 48.0
    assert result["lowest_experience"] == 12.0
    assert result["experience_std"] == pytest.approx(14.9666, rel=1e-4)

def test_get_employee_dataframe(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 30000, 24),
        Employee(102, "Amit", "HR", "Manager", 50000, 36),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_employee_dataframe()

    assert len(result) == 2
    assert list(result.columns) == [
        "Employee ID",
        "Name",
        "Department",
        "Role",
        "Salary",
        "Experience (Months)",
        "Experience (Years)",
    ]

    assert result.loc[0, "Name"] == "Rahul"
    assert result.loc[0, "Experience (Years)"] == 2.0
    assert result.loc[1, "Department"] == "HR"

def test_get_pandas_department_analytics(tmp_path):
    test_service = EmployeeService(tmp_path / "test.db")

    employees = [
        Employee(101, "Rahul", "IT", "Developer", 30000, 24),
        Employee(102, "Amit", "IT", "Tester", 50000, 36),
        Employee(103, "Priya", "HR", "Manager", 60000, 48),
    ]

    for employee in employees:
        test_service.add_employee(employee)

    result = test_service.get_pandas_department_analytics()

    assert len(result) == 2

    it = result[result["Department"] == "IT"].iloc[0]

    assert it["Employee Count"] == 2
    assert it["Average Salary"] == 40000
    assert it["Average Experience"] == 2.5