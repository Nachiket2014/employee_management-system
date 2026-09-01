from app.models.employee import Employee


class EmployeeService:
    def __init__(self):
        self._employees: list[Employee] = []

    def add_employee(self, employee: Employee) -> None:
        for existing_employee in self._employees:
            if existing_employee.employee_id == employee.employee_id:
                raise ValueError(
                    f"Employee with ID {employee.employee_id} already exists."
                )

        self._employees.append(employee)

    def get_all_employees(self) -> list[Employee]:
        return self._employees
