from pathlib import Path

from pydantic import PostgresDsn, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str
    debug: bool
    secret_key: str
    app_host: str
    app_port: int

    db_name: str

    db_url_prefix: str

    client: str

    @property
    def sqlalchemy_database_uri(self) -> str:
        return URL.create(
            drivername=self.db_url_prefix,
            database=self.db_name,
        ).render_as_string(hide_password=False)


settings = Settings()
