from app.services.employee_service import EmployeeService

# Quick test of the app as a module
service = EmployeeService()
employees = service.get_all_employees()
print(f"Module test successful! Found {len(employees)} employees in the database.")
