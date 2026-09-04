class Employee:
    @staticmethod
    def validate_data(
        employee_id: int,
        name: str,
        department: str,
        role: str,
        salary: float,
        experience: int,
    ) -> None:
        if isinstance(employee_id, bool) or not isinstance(employee_id, int) or employee_id <= 0:
            raise ValueError("Employee ID must be a positive integer.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Employee name cannot be empty.")

        if not isinstance(department, str) or not department.strip():
            raise ValueError("Employee department cannot be empty.")

        if not isinstance(role, str) or not role.strip():
            raise ValueError("Employee role cannot be empty.")

        if isinstance(salary, bool) or not isinstance(salary, (int, float)) or salary <= 0:
            raise ValueError("Salary must be a positive number.")

        if isinstance(experience, bool) or not isinstance(experience, int) or experience < 0:
            raise ValueError("Experience must be a non-negative integer.")

    def __init__(
        self,
        employee_id: int,
        name: str,
        department: str,
        role: str,
        salary: float,
        experience: int,
    ):
        self.validate_data(
            employee_id,
            name,
            department,
            role,
            salary,
            experience,
        )
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.role = role
        self.salary = salary
        self.experience = experience

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Employee):
            return NotImplemented

        return self.__dict__ == other.__dict__