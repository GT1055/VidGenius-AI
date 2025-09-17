"""
VidGenius AI - Podcast Optimization API Endpoints
"""

from typing import Optional, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.podcast_optimizer import podcast_optimizer

router = APIRouter()


class PodcastOptimizationRequest(BaseModel):
    title: str
    description: str
    category: str
    target_platforms: List[str] = ["spotify", "apple", "youtube", "google"]
    target_audience: str = "general"
    duration_minutes: Optional[int] = None
    episode_number: Optional[int] = None
    series_name: Optional[str] = None


class PodcastDistributionRequest(BaseModel):
    title: str
    description: str
    category: str
    tags: List[str]
    target_audience: str = "general"
    budget_tier: str = "basic"


class PodcastAnalyticsRequest(BaseModel):
    podcast_url: str
    platform: str = "spotify"
    competitor_urls: List[str] = []


@router.get("/status")
async def get_podcast_optimizer_status():
    """Get podcast optimization service status"""
    try:
        status = await podcast_optimizer.get_service_status()
        return {"status": "active", "features": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/optimize-podcast")
async def optimize_podcast_content(request: PodcastOptimizationRequest):
    """Optimize podcast content for multiple platforms"""
    try:
        optimization = await podcast_optimizer.optimize_podcast_content(
            title=request.title,
            description=request.description,
            category=request.category,
            target_platforms=request.target_platforms,
            target_audience=request.target_audience,
            duration_minutes=request.duration_minutes,
            episode_number=request.episode_number,
            series_name=request.series_name
        )
        return {"success": True, "optimization": optimization}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-podcast-titles")
async def generate_podcast_titles(
    topic: str,
    category: str = "general",
    count: int = 10,
    target_audience: str = "general"
):
    """Generate SEO-optimized podcast titles"""
    try:
        titles = await podcast_optimizer.generate_podcast_titles(
            topic=topic,
            category=category,
            count=count,
            target_audience=target_audience
        )
        return {"success": True, "titles": titles}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/optimize-show-notes")
async def optimize_show_notes(
    title: str,
    content: str,
    category: str = "general",
    target_platform: str = "spotify"
):
    """Optimize podcast show notes for SEO"""
    try:
        optimized_notes = await podcast_optimizer.optimize_show_notes(
            title=title,
            content=content,
            category=category,
            target_platform=target_platform
        )
        return {"success": True, "optimized_notes": optimized_notes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-distribution-strategy")
async def generate_distribution_strategy(request: PodcastDistributionRequest):
    """Generate comprehensive podcast distribution strategy"""
    try:
        strategy = await podcast_optimizer.generate_distribution_strategy(
            title=request.title,
            description=request.description,
            category=request.category,
            tags=request.tags,
            target_audience=request.target_audience,
            budget_tier=request.budget_tier
        )
        return {"success": True, "distribution_strategy": strategy}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-podcast-performance")
async def analyze_podcast_performance(request: PodcastAnalyticsRequest):
    """Analyze podcast performance and provide insights"""
    try:
        analysis = await podcast_optimizer.analyze_podcast_performance(
            podcast_url=request.podcast_url,
            platform=request.platform,
            competitor_urls=request.competitor_urls
        )
        return {"success": True, "performance_analysis": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/podcast-seo-keywords/{category}")
async def get_podcast_seo_keywords(
    category: str,
    count: int = 20,
    difficulty: str = "medium"
):
    """Get SEO keywords for podcast optimization"""
    try:
        keywords = await podcast_optimizer.get_podcast_seo_keywords(
            category=category,
            count=count,
            difficulty=difficulty
        )
        return {"success": True, "keywords": keywords}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/trending-podcast-topics")
async def get_trending_podcast_topics(
    category: str = "all",
    region: str = "global",
    time_period: str = "30_days"
):
    """Get trending podcast topics and themes"""
    try:
        trends = await podcast_optimizer.get_trending_topics(
            category=category,
            region=region,
            time_period=time_period
        )
        return {"success": True, "trending_topics": trends}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/predict-podcast-performance")
async def predict_podcast_performance(
    title: str,
    description: str,
    category: str,
    duration_minutes: int,
    platform: str = "spotify"
):
    """Predict podcast episode performance"""
    try:
        prediction = await podcast_optimizer.predict_performance(
            title=title,
            description=description,
            category=category,
            duration_minutes=duration_minutes,
            platform=platform
        )
        return {"success": True, "performance_prediction": prediction}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/content-suggestions/{category}")
async def get_podcast_content_suggestions(
    category: str,
    audience: str = "general",
    format_type: str = "interview",
    count: int = 10
):
    """Get content suggestions for podcast episodes"""
    try:
        suggestions = await podcast_optimizer.get_content_suggestions(
            category=category,
            audience=audience,
            format_type=format_type,
            count=count
        )
        return {"success": True, "content_suggestions": suggestions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/platform-optimization-guide/{platform}")
async def get_platform_optimization_guide(platform: str):
    """Get platform-specific optimization guide"""
    try:
        guide = await podcast_optimizer.get_platform_guide(platform=platform)
        return {"success": True, "optimization_guide": guide}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))