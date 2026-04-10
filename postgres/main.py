import logging
import unittest
from typing import ClassVar

from psycopg2 import OperationalError
from src.module_postgres.pkg.os_secret import get_postgres_secret
from src.module_postgres.pkg.postgres import DatabaseConfig, Postgres

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TestPostgresIntegration(unittest.TestCase):
    db_config: ClassVar[DatabaseConfig]
    postgres: ClassVar[Postgres]

    @classmethod
    def setUpClass(cls) -> None:
        """Set up test fixtures before running tests."""
        # Create database configuration using environment variables
        cls.db_config = get_postgres_secret(
            env_file_path=".env", postgres_environment=".env"
        )

        # Initialize Postgres connection
        cls.postgres = Postgres(db_config=cls.db_config, connection_strategy="simple")

        # Create test table
        query = """
        CREATE TABLE IF NOT EXISTS employees (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100) UNIQUE
        );
        """
        cls.postgres.execute_query(query=query)

    @classmethod
    def tearDownClass(cls) -> None:
        """Clean up test fixtures after running tests."""
        # Drop test table
        cls.postgres.execute_query(query="DROP TABLE IF EXISTS employees;")

    def setUp(self) -> None:
        """Clean up before each test."""
        self.postgres.execute_query(query="TRUNCATE TABLE employees RESTART IDENTITY;")

    def test_single_insert_and_fetch(self) -> None:
        """Test inserting and fetching a single record."""
        # Insert single record
        query = "INSERT INTO employees (name, email) VALUES (%s, %s);"
        employee = ("Moby Johnson", "moby.johnson@example.com")
        self.postgres.execute(query=query, value=employee)

        # Fetch and verify
        result = self.postgres.fetchall("SELECT name, email FROM employees;")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], employee)

    def test_bulk_insert_and_fetch(self) -> None:
        """Test bulk insertion and fetching of records."""
        # Bulk insert
        query = """
        INSERT INTO employees (name, email)
        VALUES %s
        ON CONFLICT DO NOTHING;
        """
        employees = [
            ("Moby", "moby@example.com"),
            ("Johnson", "johnson@example.com"),
            ("Alice", "alice@example.com"),
        ]
        self.postgres.execute_values(query=query, values=employees)

        # Fetch and verify
        result = self.postgres.fetchall(
            """
            SELECT name, email
            FROM employees
            ORDER BY name;
        """
        )
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0][0], "Alice")  # Verify first record name
        self.assertEqual(result[1][0], "Johnson")  # Verify second record name
        self.assertEqual(result[2][0], "Moby")  # Verify third record name

    def test_unique_constraint(self) -> None:
        """Test handling of unique constraint violations."""
        # Insert initial record
        query = "INSERT INTO employees (name, email) VALUES (%s, %s);"
        employee = ("Moby Johnson", "moby.johnson@example.com")
        self.postgres.execute(query=query, value=employee)

        # Attempt to insert duplicate email
        duplicate_employee = ("Different Name", "moby.johnson@example.com")
        with self.assertRaises(Exception):
            self.postgres.execute(query=query, value=duplicate_employee)

    def test_bulk_insert_with_duplicates(self) -> None:
        """Test bulk insertion with ON CONFLICT DO NOTHING."""
        insert_values_query = """
        INSERT INTO employees (name, email)
        VALUES %s
        ON CONFLICT DO NOTHING;
        """
        # First batch of employees
        employees1 = [("Moby", "moby@example.com"), ("Johnson", "johnson@example.com")]
        self.postgres.execute_values(query=insert_values_query, values=employees1)

        # Second batch with some duplicates
        employees2 = [
            ("Moby", "moby@example.com"),  # Duplicate
            ("Alice", "alice@example.com"),  # New record
        ]
        self.postgres.execute_values(query=insert_values_query, values=employees2)

        # Verify only unique records were inserted
        result = self.postgres.fetchall(
            query="""
        SELECT name, email
        FROM employees
        ORDER BY name;
        """
        )
        self.assertEqual(len(result), 3)  # Should have 3 unique records

    def test_connection(self) -> None:
        """Test database connection."""
        self.assertTrue(self.postgres.test())


if __name__ == "__main__":
    unittest.main()
