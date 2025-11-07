import pydantic_settings


class Settings(pydantic_settings.BaseSettings):
    service_name: str = "Litestar microservice"
    service_version: str = "1.0.0"
    service_environment: str = "local"
    service_debug: bool = False
    log_level: str = "info"

    db_dsn: str = "postgresql+asyncpg://postgres:password@db/postgres"
    db_pool_size: int = 5
    db_max_overflow: int = 0
    db_pool_pre_ping: bool = True

    app_host: str = "0.0.0.0"
    app_port: int = 8000


settings = Settings()
