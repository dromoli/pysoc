from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent  # directory where config.py is
ENV_PATH = BASE_DIR / ".env"  # adjust if .env is higher up

class BaseConfig(BaseSettings):
    ENV_STATE: Optional[str] = None
    model_config = SettingsConfigDict(env_file=ENV_PATH, extra="ignore")

class GlobalConfig(BaseConfig):
    DATABASE_URL: Optional[str] = None
    DB_FORCE_ROLL_BACK: bool = False

class DevConfig(GlobalConfig):
    model_config = SettingsConfigDict(env_prefix="DEV_", env_file=ENV_PATH, extra="ignore")

class TestConfig(GlobalConfig):
    DATABASE_URL: str = "sqlite:///test.db"
    DB_FORCE_ROLL_BACK: bool = True

class ProdConfig(GlobalConfig):
    model_config = SettingsConfigDict(env_prefix="PROD_", env_file=ENV_PATH, extra="ignore")

def get_config(env_state: str):
    print("env_state", env_state)
    configs = { "dev": DevConfig, "test": TestConfig, "prod": ProdConfig }
    return configs[env_state]()

config = get_config(BaseConfig().ENV_STATE)
