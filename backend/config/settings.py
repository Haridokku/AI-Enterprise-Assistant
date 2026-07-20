from pydantic_settings import BaseSettings
from pydantic import computed_field

class Settings(BaseSettings):
    project_name: str
    project_version: str
    description:str
    debug: bool
    api_v1_prefix: str
    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str
    database_echo: bool

    @computed_field
    @property
    def database_url(self) -> str:
        return(
            f"postgresql://"
            f"{self.database_user}:"
            f"{self.database_password}@"
            f"{self.database_host}:"
            f"{self.database_port}/"
            f"{self.database_name}"
        )

    

    class config:
        env_file = ".env"

settings = Settings()


# postgresql://postgres:123456@localhost:5432/AI_ENTERPRISE_DB