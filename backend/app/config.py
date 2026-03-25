from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/marketresearch"

    # Redis
    REDIS_URL: str = "redis://redis:6379/0"

    # Auth
    SECRET_KEY: str = "your-super-secret-key-change-this"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    ALGORITHM: str = "HS256"

    # Stripe
    STRIPE_SECRET_KEY: str = "sk_test_xxx"
    STRIPE_WEBHOOK_SECRET: str = "whsec_xxx"

    # AI
    ANTHROPIC_API_KEY: str = "sk-ant-xxx"
    OPENAI_API_KEY: str = "sk-xxx"

    # Email
    RESEND_API_KEY: str = "re_xxx"

    # Cloudflare R2
    R2_ACCOUNT_ID: str = "xxx"
    R2_ACCESS_KEY_ID: str = "xxx"
    R2_SECRET_ACCESS_KEY: str = "xxx"
    R2_BUCKET_NAME: str = "market-reports"
    R2_PUBLIC_URL: str = "https://pub-xxx.r2.dev"

    # Frontend
    FRONTEND_URL: str = "http://localhost:3000"

    # Google Search Console
    GOOGLE_CLIENT_EMAIL: str = "xxx"
    GOOGLE_PRIVATE_KEY: str = "xxx"
    GSC_SITE_URL: str = "https://yoursite.com"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }


settings = Settings()
