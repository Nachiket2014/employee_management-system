from app.models.employee import Employee
from app.services.employee_service import EmployeeService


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
