from app.models.employee import Employee
from app.services.employee_service import EmployeeService


def main():
    service = EmployeeService()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Employee Analytics")
        print("7. Exit")
        print("8. Export Employees to CSV")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                employee_id = int(input("Enter employee ID: "))
                name = input("Enter name: ")
                department = input("Enter department: ")
                role = input("Enter role: ")
                salary = float(input("Enter salary: "))
                years = int(input("Enter experience in years:"))
                months = int(input("Enter additional months (0-11):"))
                
                experience = Employee.experience_to_months(years,months)

                employee = Employee(
                    employee_id,
                    name,
                    department,
                    role,
                    salary,
                    experience
                )

                service.add_employee(employee)
                print("Employee added successfully.")

            except ValueError as error:
                print(f"Invalid employee data: {error}")

        elif choice == "2":
            service.display_employees()

        elif choice == "3":
            try:
                employee_id = int(input("Enter employee ID to update: "))
                name = input("Enter new name: ")
                department = input("Enter new department: ")
                role = input("Enter new role: ")
                salary = float(input("Enter new salary: "))
                years = int(input("Enter experience in years:"))
                months = int(input("Enter additional months (0-11):"))

                experience = Employee.experience_to_months(years,months)

                service.update_employee(
                    employee_id,
                    name,
                    department,
                    role,
                    salary,
                    experience
                )

                print("Employee updated successfully.")

            except ValueError as error:
                print(f"Update failed: {error}")

        elif choice == "4":
            try:
                employee_id = int(input("Enter employee ID to delete: "))

                service.delete_employee(employee_id)

                print("Employee deleted successfully.")

            except ValueError as error:
                print(f"Delete failed: {error}")

        elif choice == "5":
            try:
                employee_id = int(input("Enter employee ID to search: "))

                employee = service.search_employee(employee_id)

                print("\n===== Employee Found =====")
                print(f"Employee ID: {employee.employee_id}")
                print(f"Name: {employee.name}")
                print(f"Department: {employee.department}")
                print(f"Role: {employee.role}")
                print(f"Salary: {employee.salary}")
                print(f"Experience: {employee.experience_text}")

            except ValueError as error:
                print(f"Search failed: {error}")
        
        elif choice == "6":
            analytics = service.get_analytics()

            print("\n===== Employee Analytics =====")
            print(f"Total Employees: {analytics['total_employees']}")
            print(f"Average Salary: {analytics['average_salary']:.2f}")
            print(f"Highest Salary: {analytics['highest_salary']:.2f}")
            print(f"Lowest Salary: {analytics['lowest_salary']:.2f}")

            department_analytics = service.get_department_analytics()

            print("\n===== Department Analytics =====")

            for department in department_analytics:
                print(f"Department: {department['department']}")
                print(f"Employees: {department['employee_count']}")
                print(f"Average Salary: {department['average_salary']:.2f}")
                print()

        elif choice == "7":
            print("Thank you for using Employee Management System.")
            break

        elif choice == "8":
            try:
                file_path = service.export_employees_to_csv()
                print(f"Employees exported successfully to: {file_path}")

            except OSError as error:
                print(f"Export failed: {error}")

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()