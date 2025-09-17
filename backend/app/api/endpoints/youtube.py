"""
VidGenius AI - YouTube API Endpoints
Real-time YouTube data and optimization endpoints
"""

import math
from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional
from pydantic import BaseModel

from app.services.youtube_api import youtube_service
from app.services.performance_optimizer import performance_optimizer, playlist_optimizer
from app.services.predictive_models import music_prediction_service

router = APIRouter()

class ChannelAnalysisRequest(BaseModel):
    channel_id: str
    max_videos: Optional[int] = 50

class VideoOptimizationRequest(BaseModel):
    video_id: str

class PredictiveAnalysisRequest(BaseModel):
    title: str
    description: str
    tags: List[str]
    genre: str
    thumbnail_data: Optional[Dict] = None
    upload_time: Optional[str] = None
    channel_data: Optional[Dict] = None

@router.get("/status")
async def youtube_api_status():
    """Check YouTube API status"""
    
    if not youtube_service.api_key or youtube_service.api_key == "your_youtube_api_key_here":
        return {
            "status": "API key not configured",
            "error": "Please add your YouTube API key to environment variables",
            "required_key": "YOUTUBE_API_KEY"
        }
    
    return {
        "status": "YouTube API ready",
        "api_version": "v3",
        "features": [
            "channel_analysis",
            "video_search", 
            "trending_analysis",
            "performance_optimization",
            "predictive_modeling"
        ]
    }

@router.post("/analyze-channel")
async def analyze_channel(request: ChannelAnalysisRequest):
    """Analyze YouTube channel performance and videos"""
    
    try:
        channel_data = await youtube_service.fetch_channel_videos(
            request.channel_id, 
            request.max_videos
        )
        
        if "error" in channel_data:
            raise HTTPException(status_code=404, detail=channel_data["error"])
        
        return {
            "success": True,
            "channel_analysis": channel_data,
            "optimization_summary": {
                "total_videos": channel_data["total_videos"],
                "average_viq_score": sum(
                    v.get("viq_score", 0) for v in channel_data["videos"]
                ) / len(channel_data["videos"]) if channel_data["videos"] else 0,
                "total_views": sum(
                    v["statistics"]["viewCount"] for v in channel_data["videos"]
                )
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")

@router.post("/optimize-video")
async def optimize_video(request: VideoOptimizationRequest):
    """Get comprehensive video optimization recommendations"""
    
    try:
        analysis = await performance_optimizer.analyze_video_performance(request.video_id)
        
        if "error" in analysis:
            raise HTTPException(status_code=404, detail=analysis["error"])
        
        return {
            "success": True,
            "video_id": request.video_id,
            "performance_analysis": analysis
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Optimization error: {str(e)}")

@router.post("/predict-performance")
async def predict_video_performance(request: PredictiveAnalysisRequest):
    """Predict video performance before release using ML models"""
    
    try:
        release_data = {
            "title": request.title,
            "description": request.description,
            "tags": request.tags,
            "genre": request.genre,
            "thumbnail": request.thumbnail_data,
            "upload_time": request.upload_time,
            "channel_data": request.channel_data or {}
        }
        
        predictions = await music_prediction_service.predict_release_performance(release_data)
        
        return {
            "success": True,
            "predictions": predictions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@router.get("/search-videos")
async def search_videos(
    query: str = Query(..., description="Search query"),
    max_results: int = Query(20, description="Maximum number of results"),
    order: str = Query("relevance", description="Sort order")
):
    """Search YouTube videos with performance analysis"""
    
    try:
        search_results = await youtube_service.search_videos(query, max_results, order)
        
        if "error" in search_results:
            raise HTTPException(status_code=400, detail=search_results["error"])
        
        return {
            "success": True,
            "search_results": search_results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search error: {str(e)}")

@router.get("/trending-analysis")
async def get_trending_analysis(
    region: str = Query("IN", description="Region code"),
    category: str = Query("10", description="Category ID (10 = Music)"),
    max_results: int = Query(50, description="Maximum results")
):
    """Analyze trending videos for insights and opportunities"""
    
    try:
        trending_data = await youtube_service.get_trending_videos(region, category, max_results)
        
        if "error" in trending_data:
            raise HTTPException(status_code=400, detail=trending_data["error"])
        
        return {
            "success": True,
            "trending_analysis": trending_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trending analysis error: {str(e)}")

@router.get("/analytics-dashboard/{video_id}")
async def get_analytics_dashboard(video_id: str):
    """Get comprehensive analytics dashboard for a video"""
    
    try:
        # Get video analytics
        analytics = await youtube_service.get_video_analytics(video_id)
        
        if "error" in analytics:
            raise HTTPException(status_code=404, detail=analytics["error"])
        
        # Get performance analysis
        performance_analysis = await performance_optimizer.analyze_video_performance(video_id)
        
        return {
            "success": True,
            "video_id": video_id,
            "analytics": analytics,
            "performance_analysis": performance_analysis
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Dashboard error: {str(e)}")

@router.get("/videos")
async def get_channel_videos(channel_id: str = None):
    """Get videos from a YouTube channel"""

    try:
        from app.services.real_youtube_service import real_youtube_service

        if not channel_id:
            # Default to a real YouTube channel for testing - Google Developers
            channel_id = "UC_x5XG1OV2P6uZZ5FSM9Ttw"

        # Use real YouTube service
        videos = await real_youtube_service.get_real_channel_videos(channel_id, 10)

        return {
            "status": "success",
            "videos": videos,
            "data_source": videos[0]['data_source'] if videos else "unknown"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching videos: {str(e)}")

@router.get("/channel-stats")
async def get_channel_stats(channel_id: str = None):
    """Get channel statistics"""

    try:
        from app.services.real_youtube_service import real_youtube_service

        if not channel_id:
            # Default to a real YouTube channel for testing - Google Developers
            channel_id = "UC_x5XG1OV2P6uZZ5FSM9Ttw"

        # Use real YouTube service
        analytics = await real_youtube_service.get_real_analytics(channel_id)

        return {
            "status": "success",
            "stats": analytics,
            "data_source": analytics.get('data_source', 'unknown')
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stats: {str(e)}")

@router.post("/optimize-playlist")
async def optimize_playlist(playlist_id: str):
    """Optimize YouTube playlist for better performance"""

    try:
        playlist_analysis = await playlist_optimizer.analyze_playlist_performance(playlist_id)

        return {
            "success": True,
            "playlist_analysis": playlist_analysis
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Playlist optimization error: {str(e)}")
