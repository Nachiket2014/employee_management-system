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
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                employee_id = int(input("Enter employee ID: "))
                name = input("Enter name: ")
                department = input("Enter department: ")
                role = input("Enter role: ")
                salary = float(input("Enter salary: "))
                experience = int(input("Enter experience: "))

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
                experience = int(input("Enter new experience: "))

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
                print(f"Invalid employee data: {error}")

        elif choice == "4":
            employee_id = int(input("Enter employee ID to delete: "))

            try:
                service.delete_employee(employee_id)
                print("Employee deleted successfully.")
            except ValueError as error:
                print(error)

        elif choice == "5":
            print("Thank you for using Employee Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()