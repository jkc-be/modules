from abc import ABC, abstractmethod
from contextlib import contextmanager
from typing import Any

import psycopg2
from module_postgres.pkg.databaseconfig import DatabaseConfig
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from psycopg2.pool import SimpleConnectionPool


class ConnectionStrategy(ABC):
    """Abstract base class for connection strategies."""

    def __init__(self, db_config: DatabaseConfig):
        self.db_config = db_config

    @abstractmethod
    @contextmanager
    def get_cursor(self, autocommit: bool = False) -> Any:
        """Get a database cursor with the specified autocommit mode."""

    @abstractmethod
    def cleanup(self) -> None:
        """Clean up any resources."""


class SimpleConnectionStrategy(ConnectionStrategy):
    """Single connection strategy."""

    @contextmanager
    def get_cursor(self, autocommit: bool = False) -> Any:
        conn = None
        try:
            conn = psycopg2.connect(
                dbname=self.db_config.database,
                user=self.db_config.user,
                password=self.db_config.password,
                host=self.db_config.host,
                port=self.db_config.port,
            )

            if autocommit:
                conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

            with conn.cursor() as cursor:
                yield cursor
                if not autocommit:
                    conn.commit()

        except Exception:
            if conn and not autocommit:
                conn.rollback()
            raise
        finally:
            if conn:
                conn.close()

    def cleanup(self) -> None:
        """No cleanup needed for simple connections."""


class PoolConnectionStrategy(ConnectionStrategy):
    """Connection pool strategy."""

    def __init__(self, db_config: DatabaseConfig, minconn: int = 1, maxconn: int = 5):
        super().__init__(db_config)
        self.pool = SimpleConnectionPool(
            minconn=minconn,
            maxconn=maxconn,
            dbname=db_config.database,
            user=db_config.user,
            password=db_config.password,
            host=db_config.host,
            port=db_config.port,
        )

    @contextmanager
    def get_cursor(self, autocommit: bool = False) -> Any:
        conn = None
        try:
            conn = self.pool.getconn()

            if autocommit:
                conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

            # Ensure we're not in a transaction
            if not autocommit:
                conn.rollback()

            with conn.cursor() as cursor:
                yield cursor
                if not autocommit:
                    conn.commit()

        except Exception:
            if conn and not autocommit:
                conn.rollback()
            raise
        finally:
            if conn:
                if autocommit:
                    conn.set_isolation_level(conn.isolation_level)
                self.pool.putconn(conn)

    def cleanup(self) -> None:
        """Close all connections in the pool."""
        if self.pool:
            self.pool.closeall()
