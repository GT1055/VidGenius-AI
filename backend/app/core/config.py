"""
VidGenius AI - Production-Ready Configuration Settings
"""

import secrets
from typing import Any, Dict, List, Optional, Union
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, validator, EmailStr, HttpUrl
import os


class Settings(BaseSettings):
    """Production-ready application settings"""
    
    # Application
    APP_NAME: str = "VidGenius AI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = Field(default=True)
    API_VERSION: str = "v1"
    ENVIRONMENT: str = Field(default="development")
    SECRET_KEY: str = Field(default_factory=lambda: secrets.token_urlsafe(32))
    
    # Database Configuration
    DATABASE_URL: str = Field(
        default="sqlite:///./vidgenius.db"
    )
    DATABASE_MIN_SIZE: int = Field(default=1)
    DATABASE_MAX_SIZE: int = Field(default=10)
    
    # Redis Configuration
    REDIS_URL: str = Field(default="redis://localhost:6379/0")
    REDIS_PASSWORD: Optional[str] = Field(default=None)
    REDIS_DB: int = Field(default=0)
    
    # Authentication & Security
    JWT_SECRET: str = Field(default_factory=lambda: secrets.token_urlsafe(32))
    JWT_ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30)
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7)
    PASSWORD_MIN_LENGTH: int = Field(default=8)
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = Field(default=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://127.0.0.1:3002",
        "https://vidgenius.ai",
        "https://www.vidgenius.ai",
        "https://app.vidgenius.ai"
    ])
    
    # YouTube Data API
    YOUTUBE_API_KEY: str = Field(default="")
    YOUTUBE_CLIENT_ID: str = Field(default="")
    YOUTUBE_CLIENT_SECRET: str = Field(default="")
    
    # Google OAuth2
    GOOGLE_CLIENT_ID: str = Field(default="")
    GOOGLE_CLIENT_SECRET: str = Field(default="")
    GOOGLE_REDIRECT_URI: str = Field(default="http://localhost:8000/auth/google/callback")
    
    # AI Services
    OPENAI_API_KEY: str = Field(default="")
    OPENAI_MODEL: str = Field(default="gpt-4")
    OPENAI_MAX_TOKENS: int = Field(default=2000)
    
    # Sarvam AI (Hindi/Indian Languages)
    SARVAM_API_KEY: str = Field(default="")
    SARVAM_API_URL: str = Field(default="https://api.sarvam.ai/v1")
    
    # Payment Processing
    RAZORPAY_KEY_ID: str = Field(default="")
    RAZORPAY_KEY_SECRET: str = Field(default="")
    RAZORPAY_WEBHOOK_SECRET: str = Field(default="")
    
    STRIPE_PUBLIC_KEY: str = Field(default="")
    STRIPE_SECRET_KEY: str = Field(default="")
    STRIPE_WEBHOOK_SECRET: str = Field(default="")
    
    # Email Configuration
    SMTP_SERVER: str = Field(default="smtp.gmail.com")
    SMTP_PORT: int = Field(default=587)
    SMTP_USERNAME: Optional[str] = Field(default=None)
    SMTP_PASSWORD: Optional[str] = Field(default=None)
    FROM_EMAIL: Optional[str] = Field(default=None)
    
    # File Storage (AWS S3)
    AWS_ACCESS_KEY_ID: str = Field(default="")
    AWS_SECRET_ACCESS_KEY: str = Field(default="")
    AWS_REGION: str = Field(default="ap-south-1")
    S3_BUCKET_NAME: str = Field(default="vidgenius-ai-storage")
    
    # Monitoring & Analytics
    SENTRY_DSN: Optional[str] = Field(default=None)
    GOOGLE_ANALYTICS_ID: str = Field(default="")
    MIXPANEL_TOKEN: str = Field(default="")
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = Field(default=100)
    RATE_LIMIT_BURST: int = Field(default=200)
    
    # Background Tasks (Celery)
    CELERY_BROKER_URL: str = Field(default="redis://localhost:6379/1")
    CELERY_RESULT_BACKEND: str = Field(default="redis://localhost:6379/2")
    
    # Social Media APIs
    INSTAGRAM_CLIENT_ID: str = Field(default="")
    INSTAGRAM_CLIENT_SECRET: str = Field(default="")
    TIKTOK_CLIENT_KEY: str = Field(default="")
    TIKTOK_CLIENT_SECRET: str = Field(default="")
    
    # Feature Flags
    ENABLE_A_B_TESTING: bool = Field(default=True)
    ENABLE_PLAYLIST_FEATURES: bool = Field(default=True)
    ENABLE_BULK_OPERATIONS: bool = Field(default=True)
    ENABLE_AI_CONTENT_GENERATION: bool = Field(default=True)
    ENABLE_COMPETITION_ANALYSIS: bool = Field(default=True)
    
    # Logging Configuration
    LOG_LEVEL: str = Field(default="INFO")
    LOG_FORMAT: str = Field(default="json")
    ENABLE_REQUEST_LOGGING: bool = Field(default=True)
    
    # Performance Settings
    MAX_CONCURRENT_OPERATIONS: int = Field(default=10)
    BULK_OPERATION_BATCH_SIZE: int = Field(default=50)
    REQUEST_TIMEOUT_SECONDS: int = Field(default=30)
    
    # Frontend Environment Variables
    NEXT_PUBLIC_API_URL: str = Field(default="http://localhost:8000")
    NEXT_PUBLIC_APP_NAME: str = Field(default="VidGenius AI")
    
    # Subscription Tiers Configuration
    SUBSCRIPTION_TIERS: Dict[str, Dict[str, Any]] = {
        "free": {
            "name": "Free",
            "price_inr": 0,
            "price_usd": 0,
            "videos_per_month": 5,
            "bulk_operations": False,
            "ai_features": False,
            "ab_testing": False,
            "priority_support": False
        },
        "creator": {
            "name": "Creator",
            "price_inr": 999,
            "price_usd": 12,
            "videos_per_month": 50,
            "bulk_operations": True,
            "ai_features": True,
            "ab_testing": False,
            "priority_support": False
        },
        "professional": {
            "name": "Professional",
            "price_inr": 2499,
            "price_usd": 30,
            "videos_per_month": -1,  # Unlimited
            "bulk_operations": True,
            "ai_features": True,
            "ab_testing": True,
            "priority_support": True
        },
        "agency": {
            "name": "Agency",
            "price_inr": 4999,
            "price_usd": 60,
            "videos_per_month": -1,  # Unlimited
            "bulk_operations": True,
            "ai_features": True,
            "ab_testing": True,
            "priority_support": True,
            "multi_client": True
        }
    }
    
    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"
    
    @property
    def is_staging(self) -> bool:
        return self.ENVIRONMENT == "staging"
    
    @property
    def is_development(self) -> bool:
        return self.ENVIRONMENT == "development"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )


# Create settings instance
settings = Settings()