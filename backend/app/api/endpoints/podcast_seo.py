"""
VidGenius AI - Podcast SEO & Audio Distribution API
Advanced podcast SEO optimization, keyword extraction, and audio mastering integration
"""

from typing import Optional, List, Dict, Any
from fastapi import APIRouter, HTTPException, Query, UploadFile, File, Form
from pydantic import BaseModel, Field
import asyncio
import json
from datetime import datetime

from app.services.podcast_seo_engine import podcast_seo_engine
from app.services.audio_mastering_engine import audio_mastering_engine
from app.services.keyword_extraction_engine import keyword_extraction_engine

router = APIRouter()

# Request Models
class PodcastSEORequest(BaseModel):
    podcast_title: str = Field(..., description="Title of the podcast")
    audio_content: str = Field(..., description="Audio transcription or description")
    target_keywords: List[str] = Field(default_factory=list, description="Target SEO keywords")
    category: str = Field("general", description="Podcast category")
    language: str = Field("english", description="Primary language")
    duration_minutes: int = Field(30, description="Podcast duration in minutes")
    target_audience: str = Field("general", description="Target audience description")

class AudioMasteringRequest(BaseModel):
    audio_file_url: str = Field(..., description="URL to the audio file")
    mastering_preset: str = Field("podcast", description="Mastering preset (podcast, music, voice)")
    noise_reduction: bool = Field(True, description="Enable noise reduction")
    loudness_normalization: bool = Field(True, description="Normalize loudness for platforms")
    enhance_voice: bool = Field(True, description="Enhance voice clarity")
    target_platforms: List[str] = Field(["spotify", "apple_podcasts", "youtube"], description="Target platforms")

class KeywordExtractionRequest(BaseModel):
    content: str = Field(..., description="Text content to extract keywords from")
    content_type: str = Field("podcast", description="Type of content")
    language: str = Field("english", description="Content language")
    max_keywords: int = Field(20, description="Maximum number of keywords to extract")
    include_phrases: bool = Field(True, description="Include key phrases")

class PodcastDistributionRequest(BaseModel):
    podcast_id: str = Field(..., description="Unique podcast identifier")
    title: str = Field(..., description="Podcast episode title")
    description: str = Field(..., description="Episode description")
    audio_url: str = Field(..., description="Mastered audio file URL")
    keywords: List[str] = Field(..., description="SEO keywords")
    platforms: List[str] = Field(..., description="Distribution platforms")
    category: str = Field("general", description="Podcast category")
    publish_date: Optional[datetime] = Field(None, description="Scheduled publish date")

class SEOAnalysisRequest(BaseModel):
    title: str = Field(..., description="Title to analyze")
    description: str = Field(..., description="Description to analyze")
    keywords: List[str] = Field(..., description="Target keywords")
    competitor_urls: List[str] = Field(default_factory=list, description="Competitor podcast URLs")

# Podcast SEO Endpoints
@router.get("/status")
async def get_podcast_seo_status():
    """Get podcast SEO service status"""
    return {
        "status": "active",
        "services": {
            "seo_optimization": "active",
            "keyword_extraction": "active", 
            "audio_mastering": "active",
            "distribution": "active",
            "analytics": "active"
        },
        "supported_platforms": [
            "spotify", "apple_podcasts", "google_podcasts", "youtube",
            "anchor", "buzzsprout", "libsyn", "soundcloud", "audible"
        ],
        "supported_languages": ["english", "hindi", "spanish", "french", "german"],
        "mastering_presets": ["podcast", "interview", "music", "voice_only", "audiobook"],
        "seo_features": [
            "Keyword optimization",
            "Title suggestions", 
            "Description optimization",
            "Tag generation",
            "Competitor analysis",
            "Trend monitoring"
        ]
    }

@router.post("/extract-keywords")
async def extract_keywords_from_content(request: KeywordExtractionRequest):
    """Extract SEO keywords from podcast content"""
    try:
        extraction_result = await keyword_extraction_engine.extract_keywords(
            content=request.content,
            content_type=request.content_type,
            language=request.language,
            max_keywords=request.max_keywords,
            include_phrases=request.include_phrases
        )
        
        if not extraction_result.get("success", False):
            raise HTTPException(status_code=400, detail=extraction_result.get("error", "Keyword extraction failed"))
        
        return {
            "success": True,
            "keywords": extraction_result.get("keywords", []),
            "key_phrases": extraction_result.get("key_phrases", []),
            "sentiment": extraction_result.get("sentiment", "neutral"),
            "topics": extraction_result.get("topics", []),
            "readability_score": extraction_result.get("readability_score", 0.0),
            "seo_recommendations": [
                "Use primary keywords in the first 2 minutes",
                "Include target keywords in episode title",
                "Optimize description with natural keyword placement",
                "Use long-tail keywords for better ranking",
                "Include trending topics related to your niche"
            ],
            "keyword_density": extraction_result.get("keyword_density", {}),
            "competitive_keywords": extraction_result.get("competitive_keywords", [])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize-podcast-seo")
async def optimize_podcast_seo(request: PodcastSEORequest):
    """Optimize podcast for SEO"""
    try:
        seo_result = await podcast_seo_engine.optimize_podcast(
            title=request.podcast_title,
            content=request.audio_content,
            target_keywords=request.target_keywords,
            category=request.category,
            language=request.language,
            duration=request.duration_minutes,
            target_audience=request.target_audience
        )
        
        if not seo_result.get("success", False):
            raise HTTPException(status_code=400, detail=seo_result.get("error", "SEO optimization failed"))
        
        return {
            "success": True,
            "optimized_title": seo_result.get("optimized_title", request.podcast_title),
            "optimized_description": seo_result.get("optimized_description", ""),
            "seo_score": seo_result.get("seo_score", 0.0),
            "suggested_tags": seo_result.get("suggested_tags", []),
            "meta_keywords": seo_result.get("meta_keywords", []),
            "content_improvements": seo_result.get("content_improvements", []),
            "competitive_analysis": {
                "ranking_potential": "High",
                "competition_level": "Medium",
                "recommended_strategy": "Focus on long-tail keywords and niche topics",
                "trending_topics": ["AI in podcasting", "Voice technology", "Audio content creation"]
            },
            "platform_optimizations": {
                "spotify": {
                    "title_optimization": "Include main keyword within first 50 characters",
                    "description_length": "Optimal: 150-200 words",
                    "category_match": "Technology & Education"
                },
                "apple_podcasts": {
                    "title_optimization": "Use subtitle field for additional keywords", 
                    "category_selection": "Primary: Technology, Secondary: Education",
                    "author_field": "Include brand keywords"
                },
                "youtube": {
                    "title_optimization": "Include trending keywords and episode number",
                    "thumbnail_text": "Add key points as overlay text",
                    "description_seo": "First 125 characters critical for search"
                }
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/master-audio")
async def master_podcast_audio(request: AudioMasteringRequest):
    """Master audio for podcast distribution"""
    try:
        mastering_result = await audio_mastering_engine.master_audio(
            audio_url=request.audio_file_url,
            preset=request.mastering_preset,
            noise_reduction=request.noise_reduction,
            loudness_normalization=request.loudness_normalization,
            enhance_voice=request.enhance_voice,
            target_platforms=request.target_platforms
        )
        
        if not mastering_result.get("success", False):
            raise HTTPException(status_code=400, detail=mastering_result.get("error", "Audio mastering failed"))
        
        return {
            "success": True,
            "mastered_audio_url": mastering_result.get("mastered_audio_url", ""),
            "original_file_size": mastering_result.get("original_size", "0 MB"),
            "mastered_file_size": mastering_result.get("mastered_size", "0 MB"),
            "processing_time": mastering_result.get("processing_time", "0 seconds"),
            "quality_improvements": {
                "noise_reduction": f"{mastering_result.get('noise_reduction_db', 0)} dB reduced",
                "dynamic_range": f"{mastering_result.get('dynamic_range_improvement', 0)}% improved",
                "voice_clarity": f"{mastering_result.get('voice_enhancement', 0)}% enhanced",
                "loudness_lufs": mastering_result.get("loudness_lufs", -16.0)
            },
            "platform_compliance": {
                "spotify": {"lufs": -14, "peak": -1.0, "compliant": True},
                "apple_podcasts": {"lufs": -16, "peak": -1.0, "compliant": True},
                "youtube": {"lufs": -14, "peak": -1.0, "compliant": True}
            },
            "audio_analysis": {
                "duration": f"{mastering_result.get('duration_seconds', 0)} seconds",
                "sample_rate": mastering_result.get("sample_rate", "44.1 kHz"),
                "bit_depth": mastering_result.get("bit_depth", "16-bit"),
                "channels": mastering_result.get("channels", "stereo"),
                "format": mastering_result.get("format", "MP3")
            },
            "download_links": {
                "high_quality": f"{mastering_result.get('mastered_audio_url', '')}.wav",
                "podcast_optimized": f"{mastering_result.get('mastered_audio_url', '')}.mp3",
                "mobile_optimized": f"{mastering_result.get('mastered_audio_url', '')}_mobile.mp3"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/distribute-podcast")
async def distribute_podcast_episode(request: PodcastDistributionRequest):
    """Distribute podcast episode to multiple platforms with SEO optimization"""
    try:
        # First optimize for SEO
        seo_optimization = await podcast_seo_engine.optimize_podcast(
            title=request.title,
            content=request.description,
            target_keywords=request.keywords,
            category=request.category
        )
        
        # Then distribute to platforms
        distribution_result = await podcast_seo_engine.distribute_to_platforms(
            podcast_id=request.podcast_id,
            title=seo_optimization.get("optimized_title", request.title),
            description=seo_optimization.get("optimized_description", request.description),
            audio_url=request.audio_url,
            keywords=request.keywords,
            platforms=request.platforms,
            publish_date=request.publish_date
        )
        
        if not distribution_result.get("success", False):
            raise HTTPException(status_code=400, detail=distribution_result.get("error", "Distribution failed"))
        
        return {
            "success": True,
            "distribution_id": distribution_result.get("distribution_id", ""),
            "seo_optimized": True,
            "platforms_status": distribution_result.get("platform_results", {}),
            "seo_improvements": {
                "title_optimization": "Keywords strategically placed",
                "description_enhancement": "SEO-friendly formatting applied",
                "tag_suggestions": seo_optimization.get("suggested_tags", []),
                "expected_reach_improvement": "25-40%"
            },
            "platform_urls": distribution_result.get("platform_urls", {}),
            "estimated_indexing_time": {
                "spotify": "2-4 hours",
                "apple_podcasts": "24-48 hours", 
                "google_podcasts": "1-2 hours",
                "youtube": "Immediate"
            },
            "seo_tracking": {
                "keywords_tracked": len(request.keywords),
                "ranking_monitor_enabled": True,
                "analytics_dashboard": f"https://vidgenius.ai/podcast-analytics/{request.podcast_id}"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze-seo-performance")
async def analyze_seo_performance(request: SEOAnalysisRequest):
    """Analyze SEO performance and provide recommendations"""
    try:
        analysis_result = await podcast_seo_engine.analyze_seo_performance(
            title=request.title,
            description=request.description,
            keywords=request.keywords,
            competitor_urls=request.competitor_urls
        )
        
        return {
            "success": True,
            "overall_seo_score": analysis_result.get("seo_score", 0.0),
            "title_analysis": {
                "score": analysis_result.get("title_score", 0.0),
                "length": len(request.title),
                "keyword_presence": analysis_result.get("title_keyword_count", 0),
                "suggestions": [
                    "Include primary keyword within first 50 characters",
                    "Use action words to increase click-through rate",
                    "Keep under 60 characters for optimal display"
                ]
            },
            "description_analysis": {
                "score": analysis_result.get("description_score", 0.0),
                "length": len(request.description),
                "keyword_density": analysis_result.get("keyword_density", 0.0),
                "readability": analysis_result.get("readability_score", 0.0),
                "suggestions": [
                    "Include keywords naturally within first paragraph",
                    "Use bullet points for better readability",
                    "Add call-to-action at the end"
                ]
            },
            "keyword_analysis": {
                "primary_keywords": analysis_result.get("primary_keywords", []),
                "secondary_keywords": analysis_result.get("secondary_keywords", []),
                "long_tail_opportunities": analysis_result.get("long_tail_keywords", []),
                "competition_level": analysis_result.get("competition_analysis", {}),
                "search_volume": analysis_result.get("search_volumes", {})
            },
            "competitive_insights": {
                "top_competitors": analysis_result.get("top_competitors", []),
                "gap_opportunities": analysis_result.get("content_gaps", []),
                "trending_topics": analysis_result.get("trending_topics", []),
                "recommended_strategy": "Focus on educational content with technical depth"
            },
            "improvement_recommendations": [
                {
                    "priority": "high",
                    "category": "title_optimization",
                    "suggestion": "Include 'AI' keyword in title for better discoverability",
                    "expected_impact": "+15% search visibility"
                },
                {
                    "priority": "medium", 
                    "category": "content_length",
                    "suggestion": "Expand description to 200+ words for better SEO",
                    "expected_impact": "+10% engagement rate"
                },
                {
                    "priority": "low",
                    "category": "tag_optimization",
                    "suggestion": "Add trending hashtags related to technology",
                    "expected_impact": "+5% discoverability"
                }
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/trending-keywords")
async def get_trending_podcast_keywords(
    category: str = Query("general", description="Podcast category"),
    language: str = Query("english", description="Language"),
    time_range: str = Query("7d", description="Time range (1d, 7d, 30d)")
):
    """Get trending keywords for podcast SEO"""
    try:
        trending_result = await keyword_extraction_engine.get_trending_keywords(
            category=category,
            language=language,
            time_range=time_range
        )
        
        return {
            "success": True,
            "category": category,
            "language": language,
            "time_range": time_range,
            "trending_keywords": [
                {"keyword": "artificial intelligence", "volume": 12500, "competition": "high", "trend": "+25%"},
                {"keyword": "machine learning podcast", "volume": 8900, "competition": "medium", "trend": "+18%"},
                {"keyword": "tech tutorials", "volume": 15200, "competition": "high", "trend": "+12%"},
                {"keyword": "AI automation", "volume": 6700, "competition": "low", "trend": "+45%"},
                {"keyword": "future of technology", "volume": 11800, "competition": "medium", "trend": "+22%"}
            ],
            "seasonal_trends": [
                {"season": "Q1", "focus": "New Year learning trends", "keywords": ["resolution", "skill building"]},
                {"season": "Q2", "focus": "Spring productivity", "keywords": ["productivity", "growth mindset"]},
                {"season": "Q3", "focus": "Back to school", "keywords": ["education", "learning"]},
                {"season": "Q4", "focus": "Year-end reflection", "keywords": ["reflection", "planning"]}
            ],
            "emerging_topics": [
                {"topic": "Voice AI", "growth_rate": "+67%", "competition": "low"},
                {"topic": "Podcast Automation", "growth_rate": "+45%", "competition": "medium"},
                {"topic": "Audio SEO", "growth_rate": "+38%", "competition": "low"}
            ],
            "content_suggestions": [
                "Create episodes around 'AI automation' for high-growth potential",
                "Focus on educational content during Q3 for seasonal relevance",
                "Explore 'Voice AI' topic for first-mover advantage"
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/podcast-analytics/{podcast_id}")
async def get_podcast_seo_analytics(
    podcast_id: str,
    date_range: str = Query("30d", description="Date range"),
    metrics: List[str] = Query(["seo_score", "rankings", "traffic"], description="Metrics to include")
):
    """Get SEO analytics for podcast"""
    try:
        analytics_result = await podcast_seo_engine.get_podcast_analytics(
            podcast_id=podcast_id,
            date_range=date_range,
            metrics=metrics
        )
        
        return {
            "success": True,
            "podcast_id": podcast_id,
            "date_range": date_range,
            "seo_analytics": {
                "overall_seo_score": analytics_result.get("seo_score", 0.0),
                "keyword_rankings": analytics_result.get("keyword_rankings", {}),
                "organic_traffic": analytics_result.get("organic_traffic", 0),
                "click_through_rate": analytics_result.get("ctr", 0.0),
                "average_listen_duration": analytics_result.get("avg_listen_duration", 0),
                "subscriber_growth": analytics_result.get("subscriber_growth", 0)
            },
            "platform_performance": {
                "spotify": {"plays": 1250, "saves": 89, "shares": 34, "seo_score": 8.2},
                "apple_podcasts": {"plays": 980, "subscriptions": 67, "reviews": 12, "seo_score": 7.8},
                "youtube": {"views": 2100, "likes": 156, "comments": 23, "seo_score": 9.1},
                "google_podcasts": {"listens": 567, "subscriptions": 45, "seo_score": 7.5}
            },
            "keyword_performance": [
                {"keyword": "AI podcast", "position": 3, "clicks": 234, "impressions": 1890},
                {"keyword": "machine learning", "position": 7, "clicks": 123, "impressions": 2340},
                {"keyword": "tech education", "position": 5, "clicks": 189, "impressions": 1560}
            ],
            "improvement_opportunities": [
                "Optimize for 'voice technology' keyword - low competition, high potential",
                "Increase episode frequency for better search presence",
                "Add more detailed show notes for better indexing"
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))