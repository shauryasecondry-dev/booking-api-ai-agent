from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Your business info (shown in emails)
    BUSINESS_NAME: str = "My Clinic"

    # Simple admin password to protect accept/reject actions (still works
    # alongside JWT - either one gets you past the admin check)
    ADMIN_KEY: str = "changeme123"

    # Database (SQLite file - no separate database server needed)
    DATABASE_URL: str = "sqlite+aiosqlite:///./bookings.db"

    # Email (Gmail example - use an "App Password", not your real password)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = "your-email@gmail.com"
    SMTP_PASSWORD: str = "your-app-password"

    # JWT auth
    JWT_SECRET_KEY: str = "change-this-to-a-long-random-string"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60 * 24  # 24 hours

    # Groq AI agent
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.3-70b-versatile"

    class Config:
        env_file = ".env"


settings = Settings()
