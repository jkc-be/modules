class CustomException(Exception):
    """Custom exception for when a custom query fails"""

    def __init__(self, message: str = "Postgres operation failed"):
        self.exit_code = self.EXIT_CODE = 500
        super().__init__(message)


class SkipAndExitException(CustomException):
    """Custom exception for when start_date > first_occurrence of a ticker to trigger skipped runs"""

    EXIT_CODE = 99


class PostgresException(CustomException):
    """Custom exception for when a postgres query fails"""

    EXIT_CODE = 5432
