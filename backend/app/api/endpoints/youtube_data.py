"""
VidGenius AI - YouTube Data API Endpoints
Real-time video analysis and optimization
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from datetime import datetime

from app.services.youtube_data_api import youtube_data_api

router = APIRouter()

class VideoAnalysisRequest(BaseModel):
    video_id: str
    include_seo_score: bool = True
    include_competitors: bool = False

class ChannelAnalysisRequest(BaseModel):
    channel_id: str
    include_video_analysis: bool = True
    max_videos: int = 20

class CompetitorAnalysisRequest(BaseModel):
    channel_id: str
    competitor_channels: List[str]
    metrics: List[str] = ["subscriber_count", "avg_views", "upload_frequency"]

class KeywordResearchRequest(BaseModel):
    seed_keywords: List[str]
    category_id: str = "10"  # Music category
    region_code: str = "IN"

@router.get("/status")
async def youtube_data_service_status():
    """Check YouTube Data API service status"""
    return {
        "status": "YouTube Data API service ready",
        "version": "1.0.0",
        "features": [
            "real_time_video_analysis",
            "channel_performance_tracking",
            "competitor_intelligence",
            "seo_scoring_engine", 
            "keyword_research_tools",
            "trend_forecasting",
            "performance_predictions"
        ],
        "api_quota_remaining": "Check with /quota-status",
        "supported_regions": ["US", "IN", "GB", "CA", "AU"]
    }

@router.get("/quota-status")
async def get_quota_status():
    """Get current API quota usage"""
    return await youtube_data_api.get_quota_status()

@router.post("/analyze-video")
async def analyze_video(request: VideoAnalysisRequest):
    """Get comprehensive video analysis with SEO insights"""
    
    try:
        # Get detailed video analysis
        analysis = await youtube_data_api.get_video_details(
            request.video_id, 
            include_seo=request.include_seo_score
        )
        
        if "error" in analysis:
            raise HTTPException(status_code=404, detail=analysis["error"])
        
        # Add competitor analysis if requested
        if request.include_competitors and "channel_id" in analysis:
            competitor_data = await youtube_data_api.get_competitor_analysis(
                analysis["channel_id"],
                max_competitors=5
            )
            analysis["competitor_insights"] = competitor_data.get("competitors", [])
        
        return {
            "success": True,
            "video_analysis": analysis
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Video analysis error: {str(e)}")

@router.post("/analyze-channel")
async def analyze_channel(request: ChannelAnalysisRequest):
    """Get comprehensive channel analytics and performance insights"""
    
    try:
        # Get channel analytics
        analytics = await youtube_data_api.get_channel_analytics(
            request.channel_id,
            include_videos=request.include_video_analysis,
            max_videos=request.max_videos
        )
        
        if "error" in analytics:
            raise HTTPException(status_code=404, detail=analytics["error"])
        
        return {
            "success": True,
            "channel_analytics": analytics
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Channel analysis error: {str(e)}")

@router.get("/search-videos")
async def search_videos(
    query: str = Query(..., description="Search query for videos"),
    max_results: int = Query(25, le=50, description="Maximum number of results"),
    order: str = Query("relevance", description="Sort order"),
    published_after: Optional[str] = Query(None, description="ISO date filter"),
    duration: str = Query("any", description="Video duration filter"),
    region_code: str = Query("IN", description="Region code")
):
    """Search YouTube videos with advanced filtering"""
    
    try:
        results = await youtube_data_api.search_videos(
            query=query,
            max_results=max_results,
            order=order,
            published_after=published_after,
            duration=duration,
            region_code=region_code
        )
        
        if "error" in results:
            raise HTTPException(status_code=400, detail=results["error"])
        
        return {
            "success": True,
            "search_results": results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Video search error: {str(e)}")

@router.get("/trending-videos")
async def get_trending_videos(
    category_id: str = Query("10", description="Video category ID"),
    region_code: str = Query("IN", description="Region code"),
    max_results: int = Query(25, le=50, description="Maximum number of results")
):
    """Get trending videos with analysis"""
    
    try:
        trending = await youtube_data_api.get_trending_videos(
            category_id=category_id,
            region_code=region_code,
            max_results=max_results
        )
        
        if "error" in trending:
            raise HTTPException(status_code=400, detail=trending["error"])
        
        return {
            "success": True,
            "trending_analysis": trending
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trending analysis error: {str(e)}")

@router.post("/competitor-analysis")
async def analyze_competitors(request: CompetitorAnalysisRequest):
    """Get detailed competitor analysis and benchmarking"""
    
    try:
        analysis = await youtube_data_api.get_competitor_analysis(
            request.channel_id,
            competitor_channels=request.competitor_channels,
            metrics=request.metrics
        )
        
        if "error" in analysis:
            raise HTTPException(status_code=400, detail=analysis["error"])
        
        return {
            "success": True,
            "competitor_analysis": analysis
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Competitor analysis error: {str(e)}")

@router.post("/keyword-research")
async def research_keywords(request: KeywordResearchRequest):
    """Research keyword opportunities and trends"""
    
    try:
        research = await youtube_data_api.get_keyword_opportunities(
            seed_keywords=request.seed_keywords,
            category_id=request.category_id,
            region_code=request.region_code
        )
        
        if "error" in research:
            raise HTTPException(status_code=400, detail=research["error"])
        
        return {
            "success": True,
            "keyword_research": research
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Keyword research error: {str(e)}")

@router.get("/video-seo-score/{video_id}")
async def get_video_seo_score(video_id: str):
    """Get comprehensive SEO score for a video"""
    
    try:
        seo_score = await youtube_data_api.get_video_seo_score(video_id)
        
        if "error" in seo_score:
            raise HTTPException(status_code=404, detail=seo_score["error"])
        
        return {
            "success": True,
            "seo_analysis": seo_score
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"SEO analysis error: {str(e)}")

@router.get("/channel-insights/{channel_id}")
async def get_channel_insights(
    channel_id: str,
    days: int = Query(30, description="Analysis period in days"),
    include_predictions: bool = Query(True, description="Include performance predictions")
):
    """Get advanced channel insights and performance predictions"""
    
    try:
        insights = await youtube_data_api.get_advanced_channel_insights(
            channel_id,
            analysis_days=days,
            include_predictions=include_predictions
        )
        
        if "error" in insights:
            raise HTTPException(status_code=404, detail=insights["error"])
        
        return {
            "success": True,
            "channel_insights": insights
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Channel insights error: {str(e)}")

@router.get("/optimization-suggestions/{video_id}")
async def get_optimization_suggestions(video_id: str):
    """Get AI-powered optimization suggestions for a video"""
    
    try:
        suggestions = await youtube_data_api.get_optimization_suggestions(video_id)
        
        if "error" in suggestions:
            raise HTTPException(status_code=404, detail=suggestions["error"])
        
        return {
            "success": True,
            "optimization_suggestions": suggestions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Optimization suggestions error: {str(e)}")

@router.get("/performance-predictions/{channel_id}")
async def get_performance_predictions(
    channel_id: str,
    prediction_days: int = Query(30, description="Prediction period in days")
):
    """Get ML-powered performance predictions for channel"""
    
    try:
        predictions = await youtube_data_api.predict_channel_performance(
            channel_id,
            prediction_days=prediction_days
        )
        
        if "error" in predictions:
            raise HTTPException(status_code=404, detail=predictions["error"])
        
        return {
            "success": True,
            "performance_predictions": predictions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Performance predictions error: {str(e)}")

@router.get("/category-insights")
async def get_category_insights(
    category_id: str = Query("10", description="YouTube category ID"),
    region_code: str = Query("IN", description="Region code for analysis")
):
    """Get insights about specific content categories"""
    
    categories = {
        "1": "Film & Animation",
        "2": "Autos & Vehicles", 
        "10": "Music",
        "15": "Pets & Animals",
        "17": "Sports",
        "19": "Travel & Events",
        "20": "Gaming",
        "22": "People & Blogs",
        "23": "Comedy",
        "24": "Entertainment",
        "25": "News & Politics",
        "26": "Howto & Style",
        "27": "Education",
        "28": "Science & Technology"
    }
    
    try:
        insights = await youtube_data_api.get_category_performance_insights(
            category_id=category_id,
            region_code=region_code
        )
        
        return {
            "success": True,
            "category_name": categories.get(category_id, "Unknown"),
            "category_insights": insights
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Category insights error: {str(e)}")

@router.get("/bulk-analysis")
async def bulk_video_analysis(
    video_ids: str = Query(..., description="Comma-separated video IDs"),
    include_seo: bool = Query(True, description="Include SEO analysis")
):
    """Analyze multiple videos in bulk"""
    
    try:
        video_id_list = [vid.strip() for vid in video_ids.split(",")]
        
        if len(video_id_list) > 20:
            raise HTTPException(status_code=400, detail="Maximum 20 videos per bulk analysis")
        
        bulk_results = []
        for video_id in video_id_list:
            analysis = await youtube_data_api.get_video_details(video_id, include_seo=include_seo)
            bulk_results.append({
                "video_id": video_id,
                "analysis": analysis
            })
        
        return {
            "success": True,
            "bulk_analysis": bulk_results,
            "total_analyzed": len(bulk_results)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bulk analysis error: {str(e)}")