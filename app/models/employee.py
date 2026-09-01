class Employee:
    def __init__(
        self,
        employee_id: int,
        name: str,
        department: str,
        role: str,
        salary: float,
        experience: int,
    ):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.role = role
        self.salary = salary
        self.experience = experience
