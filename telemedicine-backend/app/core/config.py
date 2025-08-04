import os

class Config:
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "supersecret")
    JWT_ALGORITHM = "HS256"
    JWT_EXPIRE_MINUTES = 60

config = Config()
