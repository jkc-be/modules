import logging

from module_postgres.pkg.databaseconfig import DatabaseConfig

logger = logging.getLogger(__name__)

from pathlib import Path

from dotenv import dotenv_values


def get_postgres_secret(
    env_file_path: Path | str, postgres_environment: str = "dev"
) -> DatabaseConfig:
    """example in airflow: /opt/airflow/env/polygon/.env"""
    postgres_env = {
        **dotenv_values(env_file_path),
    }

    if postgres_environment not in str(env_file_path):
        raise ValueError(
            f"postgres environment {postgres_environment} is not in {env_file_path}"
        )

    _db_config = {
        # [1] SERVICE: POSTGRES
        "password": postgres_env[f"POSTGRES_PASSWORD"],
        "user": postgres_env[f"POSTGRES_USER"],
        "port": postgres_env[f"POSTGRES_PORT"],
        # common for all environments right now
        "host": postgres_env[f"POSTGRES_HOST"],
        "database": postgres_env[f"POSTGRES_DB"],
    }

    return DatabaseConfig(**_db_config)
