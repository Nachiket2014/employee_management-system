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

    def search_employee(self, employee_id: int) -> Employee:
        for employee in self._employees:
            if employee.employee_id == employee_id:
                return employee

        raise ValueError(f"Employee with ID {employee_id} not found.")

    def display_employees(self) -> None:
        employees = self.get_all_employees()

        if not employees:
            print("No employees found.")
            return

        for employee in employees:
            print(f"Employee ID: {employee.employee_id}")
            print(f"Name: {employee.name}")
            print(f"Department: {employee.department}")
            print(f"Role: {employee.role}")
            print(f"Salary: {employee.salary}")
            print(f"Experience: {employee.experience}")
            print()

    def update_employee(
        self,
        employee_id: int,
        name: str,
        department: str,
        role: str,
        salary: float,
        experience: int,
    ) -> None:
        Employee._validate_data(
            employee_id,
            name,
            department,
            role,
            salary,
            experience,
        )

        for employee in self._employees:
            if employee.employee_id == employee_id:
                employee.name = name
                employee.department = department
                employee.role = role
                employee.salary = salary
                employee.experience = experience
                return

        raise ValueError(f"Employee with ID {employee_id} not found.")

    def delete_employee(self, employee_id: int) -> None:
        for employee in self._employees:
            if employee.employee_id == employee_id:
                self._employees.remove(employee)
                return

        raise ValueError(f"Employee with ID {employee_id} not found.")