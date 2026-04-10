from dataclasses import dataclass


@dataclass
class DatabaseConfig:
    """
    A data class for storing database configuration details.

    Attributes:
        host (str): The hostname or IP address of the database server.
        database (str): The name of the database to connect to.
        user (str): The username used to authenticate with the database.
        password (str): The password used to authenticate with the database.
        port (str): The port number to use for the database connection. Defaults to 5432.
    """

    host: str
    database: str
    user: str
    password: str
    port: str = "5432"
