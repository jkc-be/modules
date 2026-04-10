import os
from abc import ABC
from dataclasses import asdict, dataclass
from datetime import timedelta
from typing import Any, Dict, Optional, TypeVar

T = TypeVar("T", bound="AirflowModels")


@dataclass
class AirflowModels(ABC):
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    def from_os_env(self: T) -> T:
        for key in self.__class__.__annotations__:
            if value := os.environ.get(key):
                setattr(self, key, value)
        return self

    def __repr__(self) -> str:
        dictionary = self.to_dict()
        return str(dictionary)


@dataclass
class AirflowDefaultArgs(AirflowModels):
    owner: str = "airflow"
    depends_on_past: bool = False
    email_on_failure: bool = False
    email_on_retry: bool = False
    retries: int = 1
    retry_delay: timedelta = timedelta(seconds=25)


@dataclass
class AirflowCommonEnv(AirflowModels):
    EXECUTION_DATE: str = "{{ ds }}"
    INTERVAL_START: str = "{{ prev_ds }}"
    INTERVAL_END: str = "{{ ds }}"
    TASK_INSTANCE: str = "{{ task_instance_key_str }}"
    DAG_ID: str = "{{ dag.dag_id }}"
    TASK_ID: str = "{{ task.task_id }}"
    LOGICAL_DATE: str = "{{ dag_run.logical_date }}"
    RUN_ID: str = "{{ run_id }}"
    DATA_INTERVAL_START: str = "{{ data_interval_start | ts }}"
    DATA_INTERVAL_END: str = "{{ data_interval_end | ts }}"
    TIMEZONE: str = "{{ dag.timezone }}"
    RUN_AGENT: str = "AIRFLOW"
    CONNECTION_STRATEGY: str = "simple"
    MULTIPLIER: Optional[str] = None
    TIMESPAN: Optional[str] = None


@dataclass
class AirflowDatabaseConfig(AirflowModels):
    POSTGRES_PASSWORD: str = ""
    POSTGRES_USER: str = ""
    POSTGRES_HOST: str = ""
    POSTGRES_PORT: str = ""
    POSTGRES_DB: str = ""

    def __init__(self, **kwargs: str) -> None:
        super().__init__()
        for kwarg in kwargs:
            setattr(self, kwarg, kwargs[kwarg])

    def __repr__(self) -> str:
        masked = self.to_dict()
        masked["POSTGRES_PASSWORD"] = "****"
        return str(masked)


class PostgresDatabaseConfig(AirflowDatabaseConfig):
    password: str = ""
    user: str = ""
    host: str = ""
    port: str = ""
    database: str = ""

    def __init__(self) -> None:
        super().__init__()
        # Use parent class to get env vars
        parent: AirflowDatabaseConfig = AirflowDatabaseConfig().from_os_env()

        # Map parent values to child attributes
        mapping = {
            "password": "POSTGRES_PASSWORD",
            "user": "POSTGRES_USER",
            "host": "POSTGRES_HOST",
            "port": "POSTGRES_PORT",
            "database": "POSTGRES_DB",
        }

        for attr, env_key in mapping.items():
            setattr(self, attr, getattr(parent, env_key))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "password": self.password,
            "user": self.user,
            "host": self.host,
            "port": self.port,
            "database": self.database,
        }
