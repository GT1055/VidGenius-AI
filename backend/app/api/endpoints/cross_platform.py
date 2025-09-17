"""
VidGenius AI - Cross-Platform Distribution API Endpoints
Instagram/TikTok optimization and distribution planning
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from enum import Enum

from app.services.cross_platform_optimizer import (
    cross_platform_optimizer,
    PlatformType,
    OptimizationStrategy
)

router = APIRouter()

class PlatformTypeEnum(str, Enum):
    instagram_reels = "instagram_reels"
    instagram_post = "instagram_post"
    instagram_story = "instagram_story"
    tiktok = "tiktok"
    youtube_shorts = "youtube_shorts"

class OptimizationStrategyEnum(str, Enum):
    viral_focused = "viral_focused"
    engagement_focused = "engagement_focused"
    educational_focused = "educational_focused"
    brand_awareness = "brand_awareness"

class ContentOptimizationRequest(BaseModel):
    content: Dict[str, Any]
    target_platform: PlatformTypeEnum
    optimization_strategy: OptimizationStrategyEnum = OptimizationStrategyEnum.engagement_focused

class DistributionPlanRequest(BaseModel):
    content: Dict[str, Any]
    target_platforms: List[PlatformTypeEnum]
    priority_strategy: OptimizationStrategyEnum = OptimizationStrategyEnum.engagement_focused

@router.get("/status")
async def cross_platform_service_status():
    """Check cross-platform optimization service status"""
    return {
        "status": "Cross-platform distribution service ready",
        "version": "1.0.0",
        "features": [
            "instagram_reels_optimization",
            "instagram_post_optimization", 
            "instagram_story_optimization",
            "tiktok_optimization",
            "youtube_shorts_optimization",
            "cross_platform_distribution",
            "trend_analysis",
            "performance_predictions"
        ],
        "supported_platforms": [
            "instagram_reels",
            "instagram_post", 
            "instagram_story",
            "tiktok",
            "youtube_shorts"
        ],
        "optimization_strategies": [
            "viral_focused",
            "engagement_focused",
            "educational_focused", 
            "brand_awareness"
        ]
    }

@router.post("/optimize-content")
async def optimize_content_for_platform(request: ContentOptimizationRequest):
    """Optimize content for specific platform with AI-powered recommendations"""
    
    try:
        platform_type = PlatformType(request.target_platform.value)
        strategy = OptimizationStrategy(request.optimization_strategy.value)
        
        optimization = await cross_platform_optimizer.optimize_content_for_platform(
            request.content,
            platform_type,
            strategy
        )
        
        if "error" in optimization:
            raise HTTPException(status_code=400, detail=optimization["error"])
        
        return {
            "success": True,
            "platform_optimization": optimization
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Content optimization error: {str(e)}")

@router.post("/create-distribution-plan")
async def create_distribution_plan(request: DistributionPlanRequest):
    """Create comprehensive cross-platform distribution plan"""
    
    try:
        platform_types = [PlatformType(p.value) for p in request.target_platforms]
        strategy = OptimizationStrategy(request.priority_strategy.value)
        
        distribution_plan = await cross_platform_optimizer.create_distribution_plan(
            request.content,
            platform_types,
            strategy
        )
        
        if "error" in distribution_plan:
            raise HTTPException(status_code=400, detail=distribution_plan["error"])
        
        return {
            "success": True,
            "distribution_plan": distribution_plan
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Distribution plan error: {str(e)}")

@router.get("/platform-trends")
async def get_platform_trends(
    platform: PlatformTypeEnum = Query(..., description="Platform to analyze"),
    category: str = Query("general", description="Content category")
):
    """Get current trends and insights for specific platform"""
    
    try:
        platform_type = PlatformType(platform.value)
        
        trends = await cross_platform_optimizer.get_platform_trends(
            platform_type,
            category
        )
        
        if "error" in trends:
            raise HTTPException(status_code=400, detail=trends["error"])
        
        return {
            "success": True,
            "platform_trends": trends
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Platform trends error: {str(e)}")

@router.get("/optimization-templates")
async def get_optimization_templates():
    """Get pre-built optimization templates for different platforms"""
    
    templates = {
        "instagram_reels": {
            "viral_music_reel": {
                "strategy": "viral_focused",
                "duration": "15-30 seconds",
                "format": "9:16 vertical",
                "key_elements": [
                    "Trending audio/music",
                    "Quick cuts every 2-3 seconds", 
                    "Text overlay with key message",
                    "Strong hook in first 3 seconds",
                    "Clear call-to-action"
                ],
                "caption_template": "🎵 [Hook question/statement] \\n\\n[Value/tip] \\n\\n[CTA] \\n\\n#reels #music #viral #trending",
                "hashtag_mix": "2 trending + 3 niche + 2 community hashtags",
                "posting_time": "Peak hours: 11AM, 1PM, 5PM, 7PM"
            },
            "educational_tutorial": {
                "strategy": "educational_focused",
                "duration": "30-60 seconds",
                "format": "9:16 vertical with clear visuals",
                "key_elements": [
                    "Step-by-step breakdown",
                    "Text overlays for each step",
                    "Before/after comparison",
                    "Save-worthy content",
                    "Tutorial music/audio"
                ],
                "caption_template": "How to [skill/topic] in [time] ✨\\n\\nStep by step: \\n1. [step]\\n2. [step]\\n3. [step]\\n\\nSave this for later! \\n\\n#tutorial #howto #learn",
                "hashtag_mix": "Educational + skill-specific + save-focused hashtags",
                "posting_time": "Learning hours: 9AM, 2PM, 6PM"
            }
        },
        
        "tiktok": {
            "viral_challenge": {
                "strategy": "viral_focused", 
                "duration": "15-30 seconds",
                "format": "9:16 vertical, quick-paced",
                "key_elements": [
                    "Trending challenge participation",
                    "Personal twist or unique angle",
                    "Popular sounds/effects",
                    "Engaging facial expressions",
                    "Quick transitions"
                ],
                "caption_template": "[Challenge context] \\n\\n[Personal angle] \\n\\n#fyp #challenge #viral #trending",
                "hashtag_mix": "Trending challenge + personal brand + viral hashtags",
                "posting_time": "Peak engagement: 6AM, 10AM, 4PM, 7PM"
            },
            "educational_content": {
                "strategy": "educational_focused",
                "duration": "30-60 seconds", 
                "format": "Clear, easy-to-follow format",
                "key_elements": [
                    "Clear value proposition upfront",
                    "Step-by-step teaching",
                    "Engaging visual demonstrations",
                    "Memorable tips/facts",
                    "Encourage saves and shares"
                ],
                "caption_template": "Things you didn't know about [topic] 🤯\\n\\n[Interesting facts/tips]\\n\\n#learnontiktok #education #tips",
                "hashtag_mix": "Educational + topic-specific + engagement hashtags",
                "posting_time": "Learning hours: 8AM, 12PM, 3PM, 8PM"
            }
        },
        
        "youtube_shorts": {
            "tutorial_short": {
                "strategy": "educational_focused",
                "duration": "30-60 seconds",
                "format": "Clear, tutorial-style presentation",
                "key_elements": [
                    "Clear value proposition in title",
                    "Step-by-step tutorial format",
                    "Subscribe reminder at end",
                    "Link to full tutorial in description",
                    "Thumbnail-style opening frame"
                ],
                "caption_template": "[Clear title] \\n\\nQuick tutorial on [topic]. Full version on my channel! \\n\\n#shorts #tutorial #howto",
                "hashtag_mix": "#shorts + topic-specific + tutorial hashtags",
                "posting_time": "YouTube peak: 2PM, 5PM, 8PM"
            }
        },
        
        "instagram_story": {
            "interactive_story": {
                "strategy": "engagement_focused",
                "duration": "5-15 seconds per slide",
                "format": "9:16 with interactive elements",
                "key_elements": [
                    "Polls and question stickers",
                    "Behind-the-scenes content",
                    "Quick tips or insights",
                    "Direct audience engagement",
                    "Story highlights for permanent content"
                ],
                "caption_template": "Behind the scenes of [content] \\n\\n[Question/poll prompt]",
                "hashtag_mix": "Story-specific + engagement hashtags (max 10)",
                "posting_time": "Active hours: 9AM, 12PM, 6PM, 9PM"
            }
        }
    }
    
    return {
        "success": True,
        "optimization_templates": templates,
        "usage_tips": [
            "Customize templates based on your niche and audience",
            "Test different templates to find what works best",
            "Always adapt trending elements to your brand voice",
            "Monitor performance and iterate on successful templates"
        ]
    }

@router.get("/platform-specs")
async def get_platform_specifications():
    """Get detailed specifications and requirements for each platform"""
    
    return {
        "success": True,
        "platform_specifications": cross_platform_optimizer.platform_specs,
        "best_practices": {
            "instagram_reels": [
                "Use trending audio for better reach",
                "Post consistently at optimal times", 
                "Engage with comments within first hour",
                "Use relevant hashtags (7-10 optimal)",
                "Create shareable, save-worthy content"
            ],
            "tiktok": [
                "Hook viewers in first 3 seconds",
                "Use trending sounds and effects",
                "Participate in challenges and trends",
                "Keep captions short and engaging",
                "Encourage user interaction (comments, duets)"
            ],
            "youtube_shorts": [
                "Clear value proposition upfront",
                "Strong call-to-action for main channel",
                "Use YouTube-specific hashtags",
                "Optimize for watch time and retention",
                "Link to longer-form content"
            ],
            "instagram_post": [
                "High-quality visuals are crucial",
                "Write engaging, story-driven captions",
                "Use mix of trending and niche hashtags",
                "Post during peak engagement times",
                "Encourage meaningful interactions"
            ],
            "instagram_story": [
                "Use interactive elements (polls, questions)",
                "Share behind-the-scenes content",
                "Create story highlights for important content",
                "Post multiple times throughout the day",
                "Drive traffic to main feed posts"
            ]
        }
    }

@router.post("/bulk-optimization")
async def bulk_optimize_content(
    contents: List[Dict[str, Any]],
    target_platforms: List[PlatformTypeEnum],
    strategy: OptimizationStrategyEnum = OptimizationStrategyEnum.engagement_focused
):
    """Optimize multiple pieces of content for multiple platforms"""
    
    try:
        if len(contents) > 10:
            raise HTTPException(status_code=400, detail="Maximum 10 pieces of content per bulk request")
        
        platform_types = [PlatformType(p.value) for p in target_platforms]
        optimization_strategy = OptimizationStrategy(strategy.value)
        
        bulk_optimizations = []
        
        for i, content in enumerate(contents):
            content_optimizations = {}
            
            for platform_type in platform_types:
                optimization = await cross_platform_optimizer.optimize_content_for_platform(
                    content,
                    platform_type,
                    optimization_strategy
                )
                content_optimizations[platform_type.value] = optimization
            
            bulk_optimizations.append({
                "content_index": i,
                "original_content": content,
                "platform_optimizations": content_optimizations
            })
        
        return {
            "success": True,
            "bulk_optimizations": bulk_optimizations,
            "total_processed": len(bulk_optimizations),
            "platforms_covered": [p.value for p in target_platforms]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bulk optimization error: {str(e)}")

@router.get("/engagement-analytics")
async def get_engagement_analytics():
    """Get cross-platform engagement analytics and insights"""
    
    analytics = {
        "platform_performance_comparison": {
            "instagram_reels": {
                "avg_engagement_rate": "6.8%",
                "best_performing_content": "Educational tutorials", 
                "optimal_posting_frequency": "1-2 times daily",
                "peak_engagement_hours": ["11:00", "17:00", "19:00"]
            },
            "tiktok": {
                "avg_engagement_rate": "9.2%", 
                "best_performing_content": "Trending challenges",
                "optimal_posting_frequency": "2-3 times daily",
                "peak_engagement_hours": ["06:00", "10:00", "16:00", "19:00"]
            },
            "youtube_shorts": {
                "avg_engagement_rate": "4.5%",
                "best_performing_content": "Quick tips and tutorials",
                "optimal_posting_frequency": "1 time daily", 
                "peak_engagement_hours": ["14:00", "17:00", "20:00"]
            }
        },
        "cross_platform_strategies": {
            "content_repurposing": {
                "effectiveness": "85%",
                "best_practices": [
                    "Adapt format to platform requirements",
                    "Customize captions and hashtags",
                    "Stagger posting times by 30 minutes",
                    "Monitor performance across all platforms"
                ]
            },
            "audience_growth": {
                "cross_promotion_impact": "+40% follower growth",
                "platform_synergy": "Instagram stories → Reels → TikTok pipeline most effective",
                "conversion_rates": {
                    "instagram_to_youtube": "12%",
                    "tiktok_to_instagram": "18%",
                    "youtube_to_instagram": "8%"
                }
            }
        },
        "trending_insights": {
            "current_trends": [
                "Educational content performing 45% better",
                "Behind-the-scenes content driving 60% more engagement", 
                "User-generated content increasing reach by 35%",
                "Cross-platform collaboration boosting growth by 50%"
            ],
            "format_trends": [
                "Vertical video content dominating all platforms",
                "Short-form content (15-30s) showing highest completion rates",
                "Interactive elements driving 3x more engagement",
                "Authentic, unpolished content outperforming highly produced content"
            ]
        }
    }
    
    return {
        "success": True,
        "engagement_analytics": analytics
    }