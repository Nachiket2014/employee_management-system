import pytest

from app.database import Database
from app.models.employee import Employee
from app.services import employee_service as employee_service_module
from app.services.employee_service import EmployeeService


@pytest.fixture
def service(tmp_path, monkeypatch):
    database_path = tmp_path / "employee_management.db"
    monkeypatch.setattr(
        employee_service_module,
        "Database",
        lambda: Database(database_path),
    )
    return EmployeeService()


def make_employee(employee_id=101):
    return Employee(employee_id, "Rahul", "IT", "Developer", 50000.0, 2)


def test_add_and_retrieve_employee(service):
    service.add_employee(make_employee())

    employees = service.get_all_employees()
    assert len(employees) == 1
    assert employees[0].employee_id == 101
    assert employees[0].name == "Rahul"


def test_duplicate_employee_id(service):
    service.add_employee(make_employee())

    with pytest.raises(ValueError, match="Employee with ID 101 already exists."):
        service.add_employee(make_employee())


def test_search_existing_employee(service):
    service.add_employee(make_employee())

    found = service.search_employee(101)

    assert found.employee_id == 101
    assert found.name == "Rahul"


def test_search_nonexisting_employee(service):
    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        service.search_employee(999)


def test_update_employee(service):
    service.add_employee(make_employee())

    service.update_employee(101, "Amit", "HR", "Manager", 60000.0, 5)

    updated = service.search_employee(101)
    assert updated.name == "Amit"
    assert updated.department == "HR"
    assert updated.role == "Manager"
    assert updated.salary == 60000.0
    assert updated.experience == 5


def test_update_nonexisting_employee(service):
    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        service.update_employee(999, "Amit", "HR", "Manager", 60000.0, 5)


def test_delete_employee(service):
    service.add_employee(make_employee())

    service.delete_employee(101)

    assert service.get_all_employees() == []


def test_delete_nonexisting_employee(service):
    with pytest.raises(ValueError, match="Employee with ID 999 not found."):
        service.delete_employee(999)
