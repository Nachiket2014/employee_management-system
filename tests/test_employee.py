import pytest

from app.models.employee import Employee


def test_employee_creation():
    employee = Employee(101, "Rahul", "IT", "Developer", 50000.0, 2)

    assert employee.employee_id == 101
    assert employee.name == "Rahul"
    assert employee.department == "IT"
    assert employee.role == "Developer"
    assert employee.salary == 50000.0
    assert employee.experience == 2


def test_invalid_employee_id():
    with pytest.raises(ValueError, match="Employee ID must be a positive integer."):
        Employee(0, "Rahul", "IT", "Developer", 50000.0, 2)


def test_invalid_employee_data():
    invalid_values = [
        ("", "IT", "Developer", 50000.0, 2, "Employee name cannot be empty."),
        ("Rahul", "", "Developer", 50000.0, 2, "Employee department cannot be empty."),
        ("Rahul", "IT", "", 50000.0, 2, "Employee role cannot be empty."),
        ("Rahul", "IT", "Developer", 0, 2, "Salary must be a positive number."),
        ("Rahul", "IT", "Developer", 50000.0, -1, "Experience must be a non-negative integer."),
    ]

    for name, department, role, salary, experience, message in invalid_values:
        with pytest.raises(ValueError, match=message):
            Employee(101, name, department, role, salary, experience)

def test_employee_text_normalization():
    employee = Employee(
        101,
        "   Nachiket    Avhad   ",
        "   Data    Analytics   ",
        "   Data    Analyst   ",
        50000.0,
        30
    )

    assert employee.name == "Nachiket Avhad"
    assert employee.department == "Data Analytics"
    assert employee.role == "Data Analyst"

@pytest.mark.parametrize(
    "years, months",
    [
        (-1, 0),
        (2, 12),
        (2.5, 3),
        (True, 2),
        (2, False),
    ],
)
def test_experience_to_months_invalid_values(years, months):
    with pytest.raises(ValueError):
        Employee.experience_to_months(years, months)    