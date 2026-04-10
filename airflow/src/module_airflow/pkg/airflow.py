import argparse
import os
from abc import ABC, abstractmethod
from typing import Any, Dict

from .models.airflowModels import AirflowCommonEnv, PostgresDatabaseConfig
from .models.exceptions import PostgresException


class AirflowParsing(ABC):
    @staticmethod
    def get_env_variables() -> AirflowCommonEnv:
        """Access all default environment variables set in DockerOperator"""
        return AirflowCommonEnv().from_os_env()

    @staticmethod
    def make_db_config() -> Dict[str, Any]:
        """Get database configuration from environment variables"""
        db_config = PostgresDatabaseConfig()
        if not db_config.password:
            raise PostgresException("Database password not set")
        return db_config.to_dict()

    @staticmethod
    def get_polygon_api_key() -> str:
        """Get Polygon API key from environment variable"""
        if not (api_key := os.environ.get("POLYGON_API_KEY")):
            raise EnvironmentError("`POLYGON_API_KEY` environment variable not set")
        return api_key

    @staticmethod
    @abstractmethod
    def parse_args() -> argparse.Namespace:
        """Parse command line arguments specific to use case"""
