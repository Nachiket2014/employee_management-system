import csv
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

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

    
    def import_employees_from_csv(
        self,
        file_path="data/exports/employees.csv",
    ):
        imported = 0
        skipped = 0

        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    employee = Employee(
                        employee_id=int(row["Employee ID"]),
                        name=row["Name"],
                        department=row["Department"],
                        role=row["Role"],
                        salary=float(row["Salary"]),
                        experience=int(row["Experience (Months)"]),
                    )

                    self.add_employee(employee)
                    imported += 1

                except (ValueError, TypeError, KeyError):
                    skipped += 1

        return {
            "imported": imported,
            "skipped": skipped,
        }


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
    
    def get_salary_distribution(self):
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    department,
                    CASE
                        WHEN salary < 30000 THEN 'Low'
                        WHEN salary <= 60000 THEN 'Medium'
                        WHEN salary <= 100000 THEN 'High'
                        ELSE 'Very High'
                    END AS salary_category,
                    COUNT(*) AS employee_count
                FROM employees
                GROUP BY department, salary_category
                ORDER BY
                    department,
                    CASE
                        WHEN salary < 30000 THEN 1
                        WHEN salary <= 60000 THEN 2
                        WHEN salary <= 100000 THEN 3
                        ELSE 4
                    END
                """
            )

            rows = cursor.fetchall()

            return [
                {
                    "department": row[0],
                    "salary_category": row[1],
                    "employee_count": row[2],
                }
                for row in rows
            ]

        finally:
            connection.close()

    def get_experience_distribution(self):
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    department,
                    CASE
                        WHEN experience < 12 THEN 'Beginner'
                        WHEN experience < 36 THEN 'Intermediate'
                        WHEN experience < 60 THEN 'Experienced'
                        ELSE 'Senior'
                    END AS experience_category,
                    COUNT(*) AS employee_count
                FROM employees
                GROUP BY department, experience_category
                ORDER BY
                    department,
                    CASE
                        WHEN experience < 12 THEN 1
                        WHEN experience < 36 THEN 2
                        WHEN experience < 60 THEN 3
                        ELSE 4
                    END
                """
            )

            rows = cursor.fetchall()

            return [
                {
                    "department": row[0],
                    "experience_category": row[1],
                    "employee_count": row[2],
                }
                for row in rows
            ]

        finally:
            connection.close()

    def get_department_performance(self):
        connection = self.db.get_connection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    department,
                    COUNT(*) AS employee_count,
                    AVG(salary) AS average_salary,
                    MAX(salary) AS highest_salary,
                    MIN(salary) AS lowest_salary,
                    AVG(experience) AS average_experience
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
                    "highest_salary": row[3],
                    "lowest_salary": row[4],
                    "average_experience": row[5],
                }
                for row in rows
            ]

        finally:
            connection.close()

    def get_numpy_salary_analytics(self):
        employees = self.get_all_employees()

        if not employees:
            return {
                "total_salary": 0,
                "average_salary": 0,
                "median_salary": 0,
                "highest_salary": 0,
                "lowest_salary": 0,
                "salary_std": 0,
            }

        salaries = np.array(
            [employee.salary for employee in employees],
            dtype=float,
        )

        return {
            "total_salary": float(np.sum(salaries)),
            "average_salary": float(np.mean(salaries)),
            "median_salary": float(np.median(salaries)),
            "highest_salary": float(np.max(salaries)),
            "lowest_salary": float(np.min(salaries)),
            "salary_std": float(np.std(salaries)),
        }

    def get_numpy_experience_analytics(self):

        employees = self.get_all_employees()

        if not employees:
            return {
                "average_experience": 0,
                "median_experience": 0,
                "highest_experience": 0,
                "lowest_experience": 0,
                "experience_std": 0,
            }

        experience = np.array(
            [employee.experience for employee in employees],
            dtype=float,
        )

        return {
            "average_experience": float(np.mean(experience)),
            "median_experience": float(np.median(experience)),
            "highest_experience": float(np.max(experience)),
            "lowest_experience": float(np.min(experience)),
            "experience_std": float(np.std(experience)),
        }
 
    def get_employee_dataframe(self):
        employees = self.get_all_employees()

        data = [
            {
                "Employee ID": employee.employee_id,
                "Name": employee.name,
                "Department": employee.department,
                "Role": employee.role,
                "Salary": employee.salary,
                "Experience (Months)": employee.experience,
                "Experience (Years)": employee.experience / 12,
            }
            for employee in employees
        ]

        return pd.DataFrame(data)

    def get_pandas_department_analytics(self):
        df = self.get_employee_dataframe()

        if df.empty:
            return pd.DataFrame(
                columns=[
                    "Department",
                    "Employee Count",
                    "Average Salary",
                    "Average Experience",
                ]
            )

        result = (
            df.groupby("Department")
            .agg(
                **{
                    "Employee Count": ("Employee ID", "count"),
                    "Average Salary": ("Salary", "mean"),
                    "Average Experience": ("Experience (Years)", "mean"),
                }
            )
            .reset_index()
        )

        return result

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

    
    def export_employees_to_excel(
        self,
        file_path="data/exports/employee_analytics.xlsx"
    ) -> str:

        employees = self.get_all_employees()
        departments = self.get_department_analytics()
        salary_data = self.get_salary_distribution()
        experience_data = self.get_experience_distribution()

        workbook = Workbook()

        # Sheet 1: Employee Data
        employee_sheet = workbook.active
        employee_sheet.title = "Employee Data"

        employee_sheet.append([
            "Employee ID",
            "Name",
            "Department",
            "Role",
            "Salary",
            "Experience (Months)",
            "Experience (Years)",
        ])

        for employee in employees:
            employee_sheet.append([
                employee.employee_id,
                employee.name,
                employee.department,
                employee.role,
                employee.salary,
                employee.experience,
                employee.experience / 12,
            ])

        # Sheet 2: Department Summary
        department_sheet = workbook.create_sheet(
            "Department Summary"
        )

        department_sheet.append([
            "Department",
            "Employee Count",
            "Average Salary",
        ])

        for item in departments:
            department_sheet.append([
                item["department"],
                item["employee_count"],
                item["average_salary"],
            ])

        # Sheet 3: Analytics Summary
        analytics_sheet = workbook.create_sheet(
            "Analytics Summary"
        )

        analytics_sheet.append(["Salary Distribution"])

        analytics_sheet.append([
            "Department",
            "Salary Category",
            "Employee Count",
        ])

        for item in salary_data:
            analytics_sheet.append([
                item["department"],
                item["salary_category"],
                item["employee_count"],
            ])

        experience_start = analytics_sheet.max_row + 2

        analytics_sheet.cell(
            row=experience_start,
            column=1,
            value="Experience Distribution",
        )

        analytics_sheet.append([
            "Department",
            "Experience Category",
            "Employee Count",
        ])

        for item in experience_data:
            analytics_sheet.append([
                item["department"],
                item["experience_category"],
                item["employee_count"],
            ])

        
        # Format Employee Data and Department Summary
        for sheet in [employee_sheet, department_sheet]:

            sheet.freeze_panes = "A2"
            sheet.auto_filter.ref = sheet.dimensions

            for cell in sheet[1]:
                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="1F4E78"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

            for column in sheet.columns:
                column_letter = get_column_letter(
                    column[0].column
                )

                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column
                )

                sheet.column_dimensions[
                    column_letter
                ].width = max_length + 4

        # Format Analytics Summary
        analytics_sheet.freeze_panes = "A3"

        # Section heading rows
        for row_number in [1, experience_start]:

            for cell in analytics_sheet[row_number][:3]:
                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="1F4E78"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

        # Table header rows
        for row_number in [2, experience_start + 1]:

            for cell in analytics_sheet[row_number][:3]:
                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="4472C4"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

        # Adjust Analytics Summary column widths
        for column in analytics_sheet.columns:

            column_letter = get_column_letter(
                column[0].column
            )

            max_length = max(
                len(str(cell.value or ""))
                for cell in column
            )

            analytics_sheet.column_dimensions[
                column_letter
            ].width = max_length + 4

        # Format salary columns
        for row in employee_sheet.iter_rows(min_row=2):
            row[4].number_format = '₹#,##0.00'

        for row in department_sheet.iter_rows(min_row=2):
            row[2].number_format = '₹#,##0.00'

        # Save workbook
        output_path = Path(file_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        workbook.save(output_path)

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