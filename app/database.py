import sqlite3
from pathlib import Path


class Database:
    """Handles SQLite database operations for the Employee Management System."""

    def __init__(self, db_path: Path | str | None = None) -> None:
        """
        Initialize the Database class.

        Args:
            db_path: Path to the SQLite database file.
                    If None, defaults to data/employee_management.db in the project root.
        """
        if db_path is None:
            # Calculate the path relative to the project root using pathlib
            # __file__ is the database.py file in the app/ directory
            script_file = Path(__file__).resolve()  # Absolute path to database.py
            project_root = script_file.parent.parent  # Go up: app/ -> project root
            db_path = project_root / "data" / "employee_management.db"
        else:
            db_path = Path(db_path)
        
        self.db_path = str(db_path)  # Store as string for sqlite3.connect()
        self._ensure_data_directory()
        self.create_table()

    def _ensure_data_directory(self) -> None:
        """Create the data directory if it does not exist."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

    def get_connection(self) -> sqlite3.Connection:
        """
        Get a connection to the SQLite database.

        Returns:
            sqlite3.Connection: A connection to the database.
        """
        return sqlite3.connect(self.db_path)

    def create_table(self) -> None:
        """Create the employees table if it does not exist."""
        connection = self.get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS employees (
                    employee_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL CHECK (TRIM(name) != ''),
                    department TEXT NOT NULL CHECK (TRIM(department) != ''),
                    role TEXT NOT NULL CHECK (TRIM(role) != ''),
                    salary REAL NOT NULL CHECK (salary > 0),
                    experience INTEGER NOT NULL CHECK (experience >= 0)
                )
                """
            )
            connection.commit()
        finally:
            connection.close()
