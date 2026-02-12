from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/students_db"

    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    postgres_db: str = "students_db"
    postgres_host: str = "localhost"
    postgres_port: str = "5432"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()