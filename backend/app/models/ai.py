"""
VidGenius AI - AI Generation Models
"""

from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class AIGeneration(Base):
    """AI generation tracking model"""
    
    __tablename__ = "ai_generations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Generation Details
    generation_type = Column(String, nullable=False)  # title, description, tags, content_idea, script
    input_data = Column(JSON, nullable=True)  # Input parameters
    output_data = Column(JSON, nullable=False)  # Generated content
    
    # Usage Tracking
    tokens_used = Column(Integer, nullable=True)
    model_used = Column(String, nullable=True)  # gpt-4, gpt-3.5-turbo, etc.
    cost = Column(String, nullable=True)  # Cost in USD
    
    # Quality Metrics
    user_rating = Column(Integer, nullable=True)  # 1-5 stars
    user_feedback = Column(Text, nullable=True)
    
    # Status
    status = Column(String, default="completed")  # pending, completed, failed
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="ai_generations")


class Competitor(Base):
    """Competitor tracking model"""
    
    __tablename__ = "competitors"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Competitor Info
    youtube_channel_id = Column(String, nullable=False)
    channel_name = Column(String, nullable=False)
    channel_url = Column(String, nullable=True)
    subscriber_count = Column(Integer, nullable=True)
    
    # Tracking Settings
    is_active = Column(String, default=True)
    track_uploads = Column(String, default=True)
    track_performance = Column(String, default=True)
    
    # Timestamps
    added_at = Column(DateTime(timezone=True), server_default=func.now())
    last_updated = Column(DateTime(timezone=True), onupdate=func.now())


class Keyword(Base):
    """Keyword research model"""
    
    __tablename__ = "keywords"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Keyword Data
    keyword = Column(String, unique=True, index=True, nullable=False)
    search_volume = Column(Integer, nullable=True)
    competition_level = Column(String, nullable=True)  # low, medium, high
    cpc = Column(String, nullable=True)  # Cost per click
    trend_direction = Column(String, nullable=True)  # rising, stable, declining
    
    # Categories
    category = Column(String, nullable=True)
    niche = Column(String, nullable=True)
    
    # Timestamps
    last_updated = Column(DateTime(timezone=True), onupdate=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())