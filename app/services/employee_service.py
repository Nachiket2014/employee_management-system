import csv
import sqlite3
from pathlib import Path

from app.database import Database
from app.models.employee import Employee


class EmployeeService:

    def __init__(self, db_path=None):
        self.db = Database(db_path)

    def add_employee(self, employee: Employee) -> None:
        Employee.validate_data(
            employee.employee_id,
            employee.name,
            employee.department,
            employee.role,
            employee.salary,
            employee.experience,
        )

        connection = self.db.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO employees (
                    employee_id,
                    name,
                    department,
                    role,
                    salary,
                    experience
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    employee.employee_id,
                    employee.name,
                    employee.department,
                    employee.role,
                    employee.salary,
                    employee.experience,
                ),
            )

            connection.commit()

        except sqlite3.IntegrityError as error:
            if "UNIQUE constraint failed" in str(error):
                raise ValueError(
                    f"Employee with ID {employee.employee_id} already exists."
                ) from error

            raise

        finally:
            connection.close()

    def get_all_employees(self) -> list[Employee]:
        connection = self.db.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    employee_id,
                    name,
                    department,
                    role,
                    salary,
                    experience
                FROM employees
                ORDER BY employee_id
                """
            )

            rows = cursor.fetchall()

            employees = []

            for row in rows:
                employee = Employee(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5],
                )

                employees.append(employee)

            return employees

        finally:
            connection.close()

    def search_employee(self, employee_id: int) -> Employee:
        Employee.validate_employee_id(employee_id)
        connection = self.db.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    employee_id,
                    name,
                    department,
                    role,
                    salary,
                    experience
                FROM employees
                WHERE employee_id = ?
                """,
                (employee_id,),
            )

            row = cursor.fetchone()

            if row is None:
                raise ValueError(
                    f"Employee with ID {employee_id} not found."
                )

            return Employee(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
            )

        finally:
            connection.close()

    def get_analytics(self) -> dict:
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    COUNT(*) AS total_employees,
                    AVG(salary) AS average_salary,
                    MAX(salary) AS highest_salary,
                    MIN(salary) AS lowest_salary
                FROM employees
                """
            )

            row = cursor.fetchone()

            return {
                "total_employees": row[0],
                "average_salary": row[1] or 0,
                "highest_salary": row[2] or 0,
                "lowest_salary": row[3] or 0,
            }

        finally:
            connection.close()

    def get_department_analytics(self):
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    department,
                    COUNT(*) AS employee_count,
                    AVG(salary) AS average_salary
                FROM employees
                GROUP BY department
                ORDER BY department
                """
            )

            rows = cursor.fetchall()

            return [
                {
                    "department": row[0],
                    "employee_count": row[1],
                    "average_salary": row[2],
                }
                for row in rows
            ]

        finally:
            connection.close()

    def export_employees_to_csv(
        self,
        file_path="data/exports/employees.csv"
    ) -> str:
        employees = self.get_all_employees()

        output_path = Path(file_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(
            output_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)

            writer.writerow(
                [
                    "Employee ID",
                    "Name",
                    "Department",
                    "Role",
                    "Salary",
                    "Experience (Months)",
                    "Experience (Readable)",
                ]
            )

            for employee in employees:
                writer.writerow(
                    [
                        employee.employee_id,
                        employee.name,
                        employee.department,
                        employee.role,
                        employee.salary,
                        employee.experience,
                        employee.experience_text,
                    ]
                )

        return str(output_path)

    def get_employee_count(self) -> int:
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                "SELECT COUNT(*) FROM employees"
            )

            return cursor.fetchone()[0]

        finally:
            connection.close()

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
            print(f"Experience: {employee.experience_text}")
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

        Employee.validate_data(
            employee_id,
            name,
            department,
            role,
            salary,
            experience,
        )

        name = Employee.normalize_text(name)
        department = Employee.normalize_text(department)
        role = Employee.normalize_text(role)

        connection = self.db.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE employees
                SET
                    name = ?,
                    department = ?,
                    role = ?,
                    salary = ?,
                    experience = ?
                WHERE employee_id = ?
                """,
                (
                    name,
                    department,
                    role,
                    salary,
                    experience,
                    employee_id,
                ),
            )

            if cursor.rowcount == 0:
                raise ValueError(
                    f"Employee with ID {employee_id} not found."
                )

            connection.commit()

        finally:
            connection.close()

    def delete_employee(self, employee_id: int) -> None:
        Employee.validate_employee_id(employee_id)
        connection = self.db.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                DELETE FROM employees
                WHERE employee_id = ?
                """,
                (employee_id,),
            )

            if cursor.rowcount == 0:
                raise ValueError(
                    f"Employee with ID {employee_id} not found."
                )

            connection.commit()

        finally:
            connection.close()