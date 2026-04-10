import logging
import sys
from typing import Any, Dict, List, Optional, Tuple, Union

from module_postgres.pkg.connectionstrategy import (
    PoolConnectionStrategy,
    SimpleConnectionStrategy,
)
from module_postgres.pkg.databaseconfig import DatabaseConfig
from psycopg2.errors import (
    DatatypeMismatch,
    ForeignKeyViolation,
    OperationalError,
    UndefinedTable,
    UniqueViolation,
)
from psycopg2.extras import execute_values

logger = logging.getLogger(__name__)

CONNECTION_STRATEGY = ("simple", "pool")


class Postgres:
    """Creates connection to postgres instance with improved transaction management"""

    def __init__(
        self,
        db_config: DatabaseConfig,
        test: bool = True,
        connection_strategy: str = "simple",
    ):
        """Initialize a Postgres connection wrapper.

        Args:
            db_config: Database configuration details
            test: Whether to test the connection on initialization
            connection_strategy: Strategy for connection management ('simple' or 'pool')
        """
        if connection_strategy not in CONNECTION_STRATEGY:
            logger.error(
                f"Invalid connection strategy '{connection_strategy}'. Must be one of {CONNECTION_STRATEGY}"
            )
            sys.exit(1)

        if connection_strategy == "simple":
            logger.info("Creating simple connection")
            self.connection_strategy = SimpleConnectionStrategy(db_config=db_config)
        elif connection_strategy == "pool":
            logger.info("Creating pool connection")
            self.connection_strategy = PoolConnectionStrategy(db_config=db_config)

        if test:
            self.test()

    def execute(
        self,
        query: str,
        params: Optional[Union[List, Tuple, Dict]] = None,
        autocommit: bool = False,
    ) -> None:
        """Execute a query without returning results.

        Args:
            query: SQL query string that may contain placeholders
            params: Parameters to substitute into the query (optional)
            autocommit: Whether to commit immediately after execution
        """
        with self.connection_strategy.get_cursor(autocommit=autocommit) as cursor:
            cursor.execute(query, params)

    def execute_and_fetch(
        self,
        query: str,
        params: Optional[Union[List, Tuple, Dict]] = None,
        autocommit: bool = False,
    ) -> List[Tuple]:
        """Execute a query and return all results.

        Args:
            query: SQL query string that may contain placeholders
            params: Parameters to substitute into the query (optional)
            autocommit: Whether to commit immediately after execution

        Returns:
            List of result tuples
        """
        with self.connection_strategy.get_cursor(autocommit=autocommit) as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()

    def fetchall(
        self, query: str, params: Optional[Union[List, Tuple, Dict]] = None
    ) -> List[Tuple]:
        """Fetch all results from a parameterized query.

        Args:
            query: SQL query string that may contain placeholders
            params: Parameters to substitute into the query (optional)

        Returns:
            List of result tuples
        """
        return self.execute_and_fetch(query, params)

    def execute_values(self, query: str, values: List[Tuple[Any, ...]]) -> None:
        """Execute bulk insert with proper transaction and error handling.

        Args:
            query: SQL bulk insert query with value template
            values: List of value tuples to insert
        """
        if not values:
            logger.info("No values to insert")
            return

        logger.info(f"Attempting to insert {len(values)} records")
        try:
            with self.connection_strategy.get_cursor() as cursor:
                execute_values(cursor, query, values)
            logger.info(f"Successfully inserted {len(values)} records")

        except UndefinedTable as e:
            logger.error(f"Table does not exist: {e}")
            logger.error(f"Query attempted: {query}")
            logger.error("Please ensure the table is created before running inserts")
            sys.exit(e)

        except DatatypeMismatch as e:
            logger.error(f"Data type mismatch in insert: {e}")
            logger.error("First row of data that caused the error:")
            logger.error(values[0] if values else "No data available")
            sys.exit(e)

        except UniqueViolation as e:
            logger.error(f"Unique constraint violation in insert: {e}")
            logger.error("This likely means duplicate records are being inserted")
            sys.exit(e)

        except ForeignKeyViolation as e:
            logger.error(f"Foreign key constraint violation in insert: {e}")
            logger.error("This likely means referenced data is missing in parent table")
            sys.exit(e)

        except Exception as e:
            logger.error(f"Unexpected error during insert: {type(e).__name__}")
            logger.error(f"Error details: {str(e)}")
            logger.error(f"Query attempted: {query}")
            if values:
                logger.error("Sample of data that caused the error:")
                logger.error(f"First row: {values[0]}")
                logger.error(f"Number of columns: {len(values[0])}")
                logger.error(f"Total rows attempted: {len(values)}")
            sys.exit(str(e))

    def test(self) -> bool:
        """Test the database connection.

        Returns:
            True if the connection is successful, False otherwise
        """
        try:
            result = self.execute_and_fetch("SELECT 1")
            return result[0][0] == 1
        except Exception as e:
            logger.error("Database connection test failed: %s", e)
            return False

    def __del__(self) -> None:
        """Ensure connection pool is closed on object destruction."""
        if hasattr(self, "connection_strategy") and self.connection_strategy:
            self.connection_strategy.cleanup()
