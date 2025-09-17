"""
VidGenius AI - Playlist Management API Endpoints
Advanced playlist creation, optimization, and analytics
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional
from pydantic import BaseModel
from enum import Enum

from app.services.playlist_manager import (
    playlist_manager, 
    PlaylistCriteria, 
    PlaylistType, 
    ContentFlow
)

router = APIRouter()

class PlaylistTypeEnum(str, Enum):
    topical = "topical"
    performance = "performance"
    trending = "trending"
    seasonal = "seasonal"
    audience = "audience"
    custom = "custom"

class ContentFlowEnum(str, Enum):
    hook_first = "hook_first"
    gradual_build = "gradual_build"
    alternating = "alternating"
    story_arc = "story_arc"
    performance_based = "performance_based"

class PlaylistCreationRequest(BaseModel):
    title: str
    description: str
    channel_id: str
    playlist_type: PlaylistTypeEnum
    content_flow: ContentFlowEnum
    max_videos: int = 20
    min_duration: Optional[int] = None
    max_duration: Optional[int] = None
    tags: List[str] = []
    target_audience: str = "general"
    language: str = "en"
    include_shorts: bool = True
    performance_threshold: float = 0.7

class PlaylistOptimizationRequest(BaseModel):
    playlist_id: str
    optimization_goals: List[str] = ["engagement", "retention", "discovery"]

class PlaylistThemeRequest(BaseModel):
    channel_id: str
    niche: str = "general"
    max_themes: int = 10

@router.get("/status")
async def playlist_service_status():
    """Check playlist management service status"""
    return {
        "status": "Playlist service ready",
        "version": "1.0.0",
        "features": [
            "smart_playlist_creation",
            "ai_optimization",
            "content_flow_strategies",
            "theme_generation",
            "performance_prediction",
            "analytics_dashboard"
        ]
    }

@router.post("/create-smart-playlist")
async def create_smart_playlist(request: PlaylistCreationRequest):
    """Create AI-optimized playlist with advanced content flow strategies"""
    
    try:
        criteria = PlaylistCriteria(
            title=request.title,
            description=request.description,
            playlist_type=PlaylistType(request.playlist_type.value),
            content_flow=ContentFlow(request.content_flow.value),
            max_videos=request.max_videos,
            min_duration=request.min_duration,
            max_duration=request.max_duration,
            tags=request.tags,
            target_audience=request.target_audience,
            language=request.language,
            include_shorts=request.include_shorts,
            performance_threshold=request.performance_threshold
        )
        
        result = await playlist_manager.create_smart_playlist(
            request.channel_id, 
            criteria
        )
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        return {
            "success": True,
            "playlist_data": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Playlist creation error: {str(e)}")

@router.post("/optimize-playlist")
async def optimize_existing_playlist(request: PlaylistOptimizationRequest):
    """Optimize existing playlist for better performance"""
    
    try:
        result = await playlist_manager.optimize_existing_playlist(
            request.playlist_id,
            request.optimization_goals
        )
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return {
            "success": True,
            "optimization_results": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Playlist optimization error: {str(e)}")

@router.post("/generate-themes")
async def generate_playlist_themes(request: PlaylistThemeRequest):
    """Generate smart playlist theme suggestions based on channel content"""
    
    try:
        result = await playlist_manager.generate_playlist_themes(
            request.channel_id,
            request.niche
        )
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return {
            "success": True,
            "theme_suggestions": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Theme generation error: {str(e)}")

@router.get("/content-flow-strategies")
async def get_content_flow_strategies():
    """Get available content flow strategies and their descriptions"""
    
    strategies = {
        "hook_first": {
            "name": "Hook First",
            "description": "Start with your most engaging content to maximize retention",
            "best_for": ["High-energy content", "Entertainment", "Music"],
            "expected_retention": "85-95%",
            "difficulty": "Easy"
        },
        "gradual_build": {
            "name": "Gradual Build",
            "description": "Build engagement gradually from moderate to high-performing content",
            "best_for": ["Educational content", "Tutorials", "Long-form content"],
            "expected_retention": "75-85%", 
            "difficulty": "Medium"
        },
        "alternating": {
            "name": "Alternating Energy",
            "description": "Alternate between high and moderate energy content",
            "best_for": ["Mixed content", "Variety shows", "Music mixes"],
            "expected_retention": "80-90%",
            "difficulty": "Medium"
        },
        "story_arc": {
            "name": "Story Arc",
            "description": "Arrange content in a narrative progression",
            "best_for": ["Series content", "Storytelling", "Documentary-style"],
            "expected_retention": "85-95%",
            "difficulty": "Hard"
        },
        "performance_based": {
            "name": "Performance Based",
            "description": "Order by video performance metrics (VIQ score)",
            "best_for": ["All content types", "Maximum views", "Discovery"],
            "expected_retention": "70-85%",
            "difficulty": "Easy"
        }
    }
    
    return {
        "success": True,
        "strategies": strategies,
        "recommendations": [
            "Use 'hook_first' for entertainment and music content",
            "Use 'gradual_build' for educational series",
            "Use 'performance_based' as a safe default option",
            "Consider 'story_arc' for narrative content",
            "Test different strategies to find what works for your audience"
        ]
    }

@router.get("/playlist-analytics/{playlist_id}")
async def get_playlist_analytics(playlist_id: str):
    """Get comprehensive analytics for a playlist"""
    
    try:
        # This would integrate with YouTube API to fetch playlist data
        # For now, return mock analytics structure
        
        analytics = {
            "playlist_id": playlist_id,
            "performance_metrics": {
                "total_views": 125000,
                "average_watch_time": "8:45",
                "session_duration": "12:30",
                "retention_rate": 78.5,
                "click_through_rate": 12.3,
                "engagement_rate": 4.2
            },
            "video_performance": {
                "top_performers": [
                    {"position": 1, "title": "Hook Video", "retention": 95.2, "views": 45000},
                    {"position": 3, "title": "High Energy Track", "retention": 88.7, "views": 38000},
                    {"position": 5, "title": "Popular Content", "retention": 82.1, "views": 42000}
                ],
                "drop_off_points": [
                    {"position": 4, "title": "Slower Video", "drop_off": 35.2},
                    {"position": 7, "title": "Low Engagement", "drop_off": 28.9}
                ]
            },
            "optimization_suggestions": [
                {
                    "type": "reorder",
                    "suggestion": "Move position 5 video to position 2 for better flow",
                    "expected_improvement": "12% retention increase"
                },
                {
                    "type": "remove",
                    "suggestion": "Consider removing position 7 video due to high drop-off",
                    "expected_improvement": "8% average retention increase"
                },
                {
                    "type": "add",
                    "suggestion": "Add similar content to position 1 video for better hooks",
                    "expected_improvement": "15% more session starts"
                }
            ],
            "audience_insights": {
                "demographics": {"18-24": 35, "25-34": 40, "35-44": 20, "45+": 5},
                "top_traffic_sources": {"Search": 45, "Suggested": 30, "Direct": 15, "External": 10},
                "geographic_distribution": {"India": 60, "US": 20, "UK": 10, "Other": 10}
            }
        }
        
        return {
            "success": True,
            "analytics": analytics
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analytics error: {str(e)}")

@router.get("/playlist-templates")
async def get_playlist_templates():
    """Get pre-built playlist templates for different content types"""
    
    templates = {
        "music_hits": {
            "name": "Music Hits Collection",
            "description": "Optimized for music content with alternating energy flow",
            "content_flow": "alternating",
            "max_videos": 25,
            "performance_threshold": 0.75,
            "target_audience": "music",
            "optimization_tips": [
                "Start with your most popular track",
                "Alternate between high and moderate energy songs",
                "End with a strong hook to encourage repeat listening"
            ]
        },
        "tutorial_series": {
            "name": "Educational Tutorial Series",
            "description": "Perfect for step-by-step learning content",
            "content_flow": "gradual_build",
            "max_videos": 15,
            "performance_threshold": 0.65,
            "target_audience": "education",
            "optimization_tips": [
                "Start with introductory content",
                "Build complexity gradually",
                "Include practice exercises between lessons"
            ]
        },
        "entertainment_mix": {
            "name": "Entertainment Mix",
            "description": "High-energy content for maximum engagement",
            "content_flow": "hook_first",
            "max_videos": 20,
            "performance_threshold": 0.8,
            "target_audience": "entertainment",
            "optimization_tips": [
                "Lead with your most viral content",
                "Maintain high energy throughout",
                "Include trending content for discovery"
            ]
        },
        "brand_showcase": {
            "name": "Brand Showcase",
            "description": "Professional content highlighting your best work",
            "content_flow": "performance_based",
            "max_videos": 12,
            "performance_threshold": 0.85,
            "target_audience": "business",
            "optimization_tips": [
                "Feature only your highest-quality content",
                "Arrange by performance metrics",
                "Keep playlist concise and impactful"
            ]
        }
    }
    
    return {
        "success": True,
        "templates": templates,
        "usage_tips": [
            "Choose templates based on your content type",
            "Customize thresholds based on your channel performance",
            "Test different templates to see what works best",
            "Update playlists regularly with new content"
        ]
    }

@router.post("/bulk-optimize")
async def bulk_optimize_playlists(
    channel_id: str = Query(..., description="Channel ID"),
    optimization_goals: List[str] = Query(["engagement", "retention"], description="Optimization goals")
):
    """Optimize all playlists for a channel"""
    
    try:
        # This would fetch all playlists for a channel and optimize them
        # For now, return a mock response
        
        optimization_results = {
            "channel_id": channel_id,
            "total_playlists_processed": 8,
            "optimization_summary": {
                "improved_playlists": 6,
                "no_changes_needed": 2,
                "average_improvement": "18.5%",
                "total_time_saved": "2.5 hours"
            },
            "detailed_results": [
                {
                    "playlist_name": "Top Music Hits",
                    "changes_made": 3,
                    "expected_improvement": "22% retention increase",
                    "status": "optimized"
                },
                {
                    "playlist_name": "Tutorial Series",
                    "changes_made": 2,
                    "expected_improvement": "15% better flow",
                    "status": "optimized"
                }
            ],
            "next_steps": [
                "Monitor performance for 7 days",
                "Update thumbnails for consistency",
                "Add new high-performing content to playlists"
            ]
        }
        
        return {
            "success": True,
            "bulk_optimization": optimization_results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bulk optimization error: {str(e)}")