from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    WORKER_COUNT: int = 4
    JOB_QUEUE_MAXIMIZE: int = 100
    HTTP_TIMEOUT: float = 3.0


settings = Settings()