from app.models.employee import Employee
from app.services.employee_service import EmployeeService
import pytest


service = EmployeeService()

employee = Employee(
    101,
    "Rahul",
    "IT",
    "Developer",
    50000.0,
    2
)

service.add_employee(employee)
service.display_employees()

employees = service.get_all_employees()

print("Number of employees:", len(employees))
print("Employee name:", employees[0].name)
print("Employee ID:", employees[0].employee_id)



duplicate_employee= Employee(
    101,
    "Amit",
    "HR",
    "Manager",
    60000.0,
    5
)
try:
    service.add_employee(duplicate_employee)
except ValueError as error:
    print("Duplicate test:", error)
print("\nBefore update:")
service.display_employees()

service.update_employee(101, "Amit", "HR", "Manager", 60000.0, 5)

print("\nAfter update:")
service.display_employees()                 
print("\nBefore delete:")
service.display_employees()

service.delete_employee(101)

print("\nAfter delete:")
service.display_employees()
print("\nTesting delete for non-existing employee:")
try:
    service.delete_employee(999)
except ValueError as error:
    print("Delete test:", error)


def test_employee_service_operations():
    test_service = EmployeeService()
    test_employee = Employee(102, "Test User", "IT", "Developer", 55000.0, 3)

    test_service.add_employee(test_employee)

    assert test_service.get_all_employees() == [test_employee]


def test_update_rejects_invalid_data():
    test_service = EmployeeService()
    test_service.add_employee(Employee(103, "Test User", "IT", "Developer", 55000.0, 3))

    with pytest.raises(ValueError, match="Employee name cannot be empty."):
        test_service.update_employee(103, "", "IT", "Developer", 55000.0, 3)


def test_search_existing_employee():
    test_service = EmployeeService()
    test_employee = Employee(104, "John Doe", "IT", "Developer", 60000.0, 4)
    
    test_service.add_employee(test_employee)
    
    found_employee = test_service.search_employee(104)
    
    assert found_employee == test_employee
    assert found_employee.name == "John Doe"
    assert found_employee.employee_id == 104


def test_search_nonexisting_employee():
    test_service = EmployeeService()
    test_employee = Employee(105, "Jane Smith", "HR", "Manager", 70000.0, 5)
    
    test_service.add_employee(test_employee)
    
    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        test_service.search_employee(999)
