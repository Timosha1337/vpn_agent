from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_issuer:str = "vpn-backend"
    jwt_audience:str = "vpn-agent"

    class Config:
        env_file = ".env"
settings = Settings()