"""
VidGenius AI - Video Models
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON, Text, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Video(Base):
    """Video model"""
    
    __tablename__ = "videos"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # YouTube Data
    youtube_video_id = Column(String, unique=True, index=True, nullable=False)
    title = Column(Text, nullable=False)
    description = Column(Text, nullable=True)
    tags = Column(JSON, nullable=True)  # Array of strings
    thumbnail_url = Column(String, nullable=True)
    
    # SEO Scores
    seo_score = Column(Integer, nullable=True)
    title_score = Column(Integer, nullable=True)
    thumbnail_score = Column(Integer, nullable=True)
    description_score = Column(Integer, nullable=True)
    tags_score = Column(Integer, nullable=True)
    
    # AI Predictions
    predicted_views = Column(Integer, nullable=True)
    viral_probability = Column(Float, nullable=True)
    optimal_upload_time = Column(DateTime, nullable=True)
    
    # Optimization Status
    is_optimized = Column(Boolean, default=False)
    ai_optimized = Column(Boolean, default=False)
    last_optimized_at = Column(DateTime, nullable=True)
    
    # Performance Data
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    watch_time_minutes = Column(Float, default=0)
    ctr = Column(Float, nullable=True)  # Click-through rate
    
    # Metadata
    duration = Column(Integer, nullable=True)  # Duration in seconds
    upload_date = Column(DateTime, nullable=True)
    status = Column(String, default="active")  # active, archived, deleted
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="videos")
    analytics = relationship("VideoAnalytics", back_populates="video")


class VideoAnalytics(Base):
    """Video analytics model for historical data"""
    
    __tablename__ = "video_analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False)
    
    # Metrics
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    watch_time_minutes = Column(Float, default=0)
    ctr = Column(Float, nullable=True)
    subscribers_gained = Column(Integer, default=0)
    
    # Timestamps
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    video = relationship("Video", back_populates="analytics")