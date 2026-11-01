import math


class Employee:
    @staticmethod
    def validate_employee_id(employee_id: int) -> None:
        if (
            isinstance(employee_id, bool)
            or not isinstance(employee_id, int)
            or employee_id <= 0
        ):
            raise ValueError("Employee ID must be a positive integer.")

    @staticmethod
    def validate_data(
        employee_id: int,
        name: str,
        department: str,
        role: str,
        salary: float,
        experience: int,
    ) -> None:
        Employee.validate_employee_id(employee_id)

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Employee name cannot be empty.")

        if not isinstance(department, str) or not department.strip():
            raise ValueError("Employee department cannot be empty.")

        if not isinstance(role, str) or not role.strip():
            raise ValueError("Employee role cannot be empty.")

        if (
            isinstance(salary, bool)
            or not isinstance(salary, (int, float))
            or not math.isfinite(salary)
            or salary <= 0
        ):
            raise ValueError("Salary must be a positive number.")

        if (
            isinstance(experience, bool)
            or not isinstance(experience, int)
            or experience < 0
        ):
            raise ValueError("Experience must be a non-negative integer.")
    
    @staticmethod
    def normalize_text(value: str) -> str:
        return " ".join(value.split())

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
        self.name = self.normalize_text(name)
        self.department = self.normalize_text(department)
        self.role = self.normalize_text(role)
        self.salary = salary

        # Experience is stored internally as total months.
        self.experience = experience

    @property
    def experience_text(self) -> str:
        years = self.experience // 12
        months = self.experience % 12

        parts = []

        if years:
            parts.append(f"{years} year" if years == 1 else f"{years} years")

        if months:
            parts.append(
                f"{months} month" if months == 1 else f"{months} months"
            )

        return " ".join(parts) if parts else "0 months"

    @staticmethod
    def experience_to_months(years: int, months: int) -> int:
        if (
            isinstance(years, bool)
            or not isinstance(years, int)
            or years < 0
        ):
            raise ValueError("Years must be a non-negative integer.")

        if (
            isinstance(months, bool)
            or not isinstance(months, int)
            or months < 0
            or months > 11
        ):
            raise ValueError("Months must be an integer between 0 and 11.")

        return (years * 12) + months

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Employee):
            return NotImplemented

        return self.__dict__ == other.__dict__