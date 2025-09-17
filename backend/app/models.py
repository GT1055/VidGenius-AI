"""
VidGenius AI - Database Models
"""

from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import datetime


class User(Base):
    """User model for authentication"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(256), nullable=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True)

    # Relationships
    channels = relationship("YouTubeChannel", back_populates="user", cascade="all, delete-orphan")
    oauth_tokens = relationship("UserOAuthToken", back_populates="user", cascade="all, delete-orphan")


class YouTubeChannel(Base):
    """YouTube Channel model for storing channel data"""
    __tablename__ = "youtube_channels"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # YouTube channel info
    channel_id = Column(String(100), unique=True, index=True, nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    custom_url = Column(String(100))
    published_at = Column(DateTime)
    thumbnail_url = Column(String(500))
    country = Column(String(10))
    default_language = Column(String(10))

    # Channel statistics
    subscriber_count = Column(BigInteger, default=0)
    video_count = Column(Integer, default=0)
    view_count = Column(BigInteger, default=0)
    uploads_playlist_id = Column(String(100))

    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True)

    # Relationships
    user = relationship("User", back_populates="channels")


class UserOAuthToken(Base):
    """Store OAuth tokens for users"""
    __tablename__ = "user_oauth_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # OAuth provider info
    provider = Column(String(50), nullable=False)  # 'google', 'youtube', etc.
    access_token = Column(Text, nullable=False)
    refresh_token = Column(Text)
    token_type = Column(String(20), default="Bearer")
    expires_at = Column(DateTime)
    scope = Column(Text)

    # User profile info from OAuth
    provider_user_id = Column(String(100))  # Google user ID
    provider_email = Column(String(100))
    provider_name = Column(String(200))
    provider_picture = Column(String(500))

    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True)

    # Relationships
    user = relationship("User", back_populates="oauth_tokens")


class VideoAnalytics(Base):
    """Store video analytics data"""
    __tablename__ = "video_analytics"

    id = Column(Integer, primary_key=True, index=True)
    channel_id = Column(String(100), ForeignKey("youtube_channels.channel_id"), nullable=False)
    video_id = Column(String(100), nullable=False)

    # Video basic info
    title = Column(String(500))
    published_at = Column(DateTime)
    duration = Column(String(20))  # ISO 8601 duration format

    # Analytics data
    views = Column(BigInteger, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    estimated_minutes_watched = Column(BigInteger, default=0)
    average_view_duration = Column(Integer, default=0)  # in seconds
    subscribers_gained = Column(Integer, default=0)
    subscribers_lost = Column(Integer, default=0)

    # Derived metrics
    engagement_rate = Column(String(10))  # percentage as string
    like_ratio = Column(String(10))  # percentage as string
    retention_rate = Column(String(10))  # percentage as string

    # Date for which the analytics are recorded
    analytics_date = Column(DateTime, nullable=False)

    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class ChannelAnalytics(Base):
    """Store channel-level analytics data"""
    __tablename__ = "channel_analytics"

    id = Column(Integer, primary_key=True, index=True)
    channel_id = Column(String(100), ForeignKey("youtube_channels.channel_id"), nullable=False)

    # Analytics data
    views = Column(BigInteger, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    estimated_minutes_watched = Column(BigInteger, default=0)
    average_view_duration = Column(Integer, default=0)  # in seconds
    subscribers_gained = Column(Integer, default=0)
    subscribers_lost = Column(Integer, default=0)

    # Date range for analytics
    analytics_date = Column(DateTime, nullable=False)
    date_range_days = Column(Integer, default=1)

    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())