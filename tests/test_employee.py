from app.models.employee import Employee


employee = Employee(
    101,
    "Rahul",
    "IT",
    "Developer",
    50000.0,
    2
)

print("Employee ID:", employee.employee_id)
print("Name:", employee.name)
print("Department:", employee.department)
print("Role:", employee.role)
print("Salary:", employee.salary)
print("Experience:", employee.experience)