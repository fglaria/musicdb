from dotenv import load_dotenv
from pathlib import Path
import configparser
import os

_ = load_dotenv()

_config_file_path: Path = Path(os.environ["CONFIG_FILE_PATH"])

_config: configparser.ConfigParser = configparser.ConfigParser()
_config.read(filenames=_config_file_path)

class Settings:
    name: str = _config["APP"]["NAME"]
    environment: str = os.environ["ENVIRONMENT"]
    full_name: str = f"{name} - {environment}"
    version: str = _config["APP"]["VERSION"]

class DBSettings:
    uri: str = os.environ["NEO4J_URI"]
    username: str = os.environ["NEO4J_USERNAME"]
    password: str = os.environ["NEO4J_PASSWORD"]
    database: str = os.environ["NEO4J_DATABASE"]
    aura_instance_id: str = os.environ["AURA_INSTANCEID"]
    aura_instance_name: str = os.environ["AURA_INSTANCENAME"]

settings: Settings = Settings()
db_settings: DBSettings = DBSettings()
