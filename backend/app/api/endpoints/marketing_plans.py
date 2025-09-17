"""
VidGenius AI - Marketing Plans API Endpoints
Comprehensive organic and paid promotion strategies
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from enum import Enum

from app.services.marketing_plan_generator import (
    marketing_plan_generator,
    MarketingGoal,
    ContentType,
    BudgetTier
)

router = APIRouter()

class MarketingGoalEnum(str, Enum):
    brand_awareness = "brand_awareness"
    subscriber_growth = "subscriber_growth"
    view_maximization = "view_maximization"
    engagement_boost = "engagement_boost"
    monetization_focus = "monetization_focus"
    viral_reach = "viral_reach"

class ContentTypeEnum(str, Enum):
    music_video = "music_video"
    tutorial = "tutorial"
    entertainment = "entertainment"
    educational = "educational"
    lifestyle = "lifestyle"
    business = "business"
    gaming = "gaming"
    tech_review = "tech_review"
    podcast = "podcast"

class BudgetTierEnum(str, Enum):
    no_budget = "no_budget"          # $0
    micro_budget = "micro_budget"    # $50-200/month
    small_budget = "small_budget"    # $200-1000/month  
    medium_budget = "medium_budget"  # $1000-5000/month
    large_budget = "large_budget"    # $5000+/month

class MarketingPlanRequest(BaseModel):
    channel_data: Dict[str, Any]
    content_info: Dict[str, Any]
    marketing_goals: List[MarketingGoalEnum]
    budget_tier: BudgetTierEnum
    content_type: ContentTypeEnum
    timeline_months: int = 3

class CreatorPainPoint(BaseModel):
    pain_point: str
    severity: str  # "high", "medium", "low"
    category: str  # "content_creation", "growth", "monetization", "technical"

@router.get("/status")
async def marketing_plans_service_status():
    """Check marketing plans service status"""
    return {
        "status": "Marketing Plans service ready",
        "version": "1.0.0",
        "features": [
            "comprehensive_marketing_plans",
            "organic_growth_strategies", 
            "paid_promotion_campaigns",
            "roi_projections",
            "cross_platform_integration",
            "creator_pain_point_solutions",
            "real_world_practical_guidance"
        ],
        "supported_goals": [
            "brand_awareness",
            "subscriber_growth", 
            "view_maximization",
            "engagement_boost",
            "monetization_focus",
            "viral_reach"
        ],
        "budget_tiers": [
            "no_budget ($0)",
            "micro_budget ($50-200/month)",
            "small_budget ($200-1000/month)",
            "medium_budget ($1000-5000/month)",
            "large_budget ($5000+/month)"
        ]
    }

@router.post("/generate-plan")
async def generate_marketing_plan(request: MarketingPlanRequest):
    """Generate comprehensive marketing plan with organic and paid strategies"""
    
    try:
        # Convert enums to actual enum types
        goals = [MarketingGoal(goal.value) for goal in request.marketing_goals]
        budget_tier = BudgetTier(request.budget_tier.value)
        content_type = ContentType(request.content_type.value)
        
        # Generate comprehensive plan
        marketing_plan = await marketing_plan_generator.generate_comprehensive_marketing_plan(
            request.channel_data,
            request.content_info,
            goals,
            budget_tier,
            content_type,
            request.timeline_months
        )
        
        if "error" in marketing_plan:
            raise HTTPException(status_code=400, detail=marketing_plan["error"])
        
        return {
            "success": True,
            "marketing_plan": marketing_plan
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Marketing plan generation error: {str(e)}")

@router.get("/creator-pain-points")
async def get_creator_pain_points():
    """Get comprehensive list of creator pain points and VidGenius solutions"""
    
    pain_points_solutions = {
        "content_creation_challenges": {
            "pain_points": [
                {
                    "issue": "Running out of content ideas",
                    "severity": "high",
                    "frequency": "90% of creators",
                    "vidgenius_solution": "AI-powered content idea generator with trend analysis and competitor insights"
                },
                {
                    "issue": "Creating engaging thumbnails consistently", 
                    "severity": "high",
                    "frequency": "85% of creators",
                    "vidgenius_solution": "AI thumbnail generator with A/B testing and performance optimization"
                },
                {
                    "issue": "Writing compelling titles and descriptions",
                    "severity": "medium",
                    "frequency": "75% of creators",
                    "vidgenius_solution": "SEO-optimized title/description generator with keyword research"
                },
                {
                    "issue": "Finding the right tags and keywords",
                    "severity": "medium", 
                    "frequency": "80% of creators",
                    "vidgenius_solution": "Real-time trending keyword analysis with competitor tag research"
                }
            ]
        },
        "growth_and_distribution_challenges": {
            "pain_points": [
                {
                    "issue": "Low video views despite good content",
                    "severity": "high",
                    "frequency": "95% of creators",
                    "vidgenius_solution": "Comprehensive SEO analysis, optimal posting times, and cross-platform distribution strategy"
                },
                {
                    "issue": "Slow subscriber growth",
                    "severity": "high", 
                    "frequency": "90% of creators",
                    "vidgenius_solution": "Subscriber growth optimization with audience analysis and engagement strategies"
                },
                {
                    "issue": "Understanding what content works",
                    "severity": "medium",
                    "frequency": "70% of creators", 
                    "vidgenius_solution": "Predictive analytics with content performance forecasting and optimization recommendations"
                },
                {
                    "issue": "Getting lost in the algorithm",
                    "severity": "high",
                    "frequency": "85% of creators",
                    "vidgenius_solution": "Algorithm optimization strategies with real-time trend integration and timing optimization"
                }
            ]
        },
        "monetization_challenges": {
            "pain_points": [
                {
                    "issue": "Not reaching monetization thresholds",
                    "severity": "high",
                    "frequency": "60% of new creators",
                    "vidgenius_solution": "Monetization roadmap with subscriber and watch time optimization strategies"
                },
                {
                    "issue": "Low revenue per subscriber",
                    "severity": "medium",
                    "frequency": "70% of monetized creators",
                    "vidgenius_solution": "Revenue optimization strategies with audience analysis and conversion optimization"
                },
                {
                    "issue": "Understanding sponsorship opportunities",
                    "severity": "medium",
                    "frequency": "65% of creators",
                    "vidgenius_solution": "Sponsorship readiness analysis with brand alignment and pricing guidance"
                }
            ]
        },
        "technical_and_workflow_challenges": {
            "pain_points": [
                {
                    "issue": "Managing multiple platforms efficiently",
                    "severity": "high",
                    "frequency": "80% of multi-platform creators",
                    "vidgenius_solution": "Unified cross-platform management with automated content adaptation and posting schedules"
                },
                {
                    "issue": "Analyzing performance across platforms",
                    "severity": "medium",
                    "frequency": "75% of creators",
                    "vidgenius_solution": "Centralized analytics dashboard with cross-platform performance insights"
                },
                {
                    "issue": "Time management and consistency",
                    "severity": "high",
                    "frequency": "85% of creators",
                    "vidgenius_solution": "Automated workflow management with content calendar and batch processing tools"
                },
                {
                    "issue": "Keeping up with platform algorithm changes",
                    "severity": "high",
                    "frequency": "90% of creators",
                    "vidgenius_solution": "Real-time algorithm updates with automatic strategy adjustments and notifications"
                }
            ]
        }
    }
    
    return {
        "success": True,
        "creator_pain_points": pain_points_solutions,
        "vidgenius_advantage": [
            "All-in-one solution addressing every major pain point",
            "AI-powered automation reducing manual work by 80%",
            "Real-time data and insights for immediate optimization",
            "Cross-platform integration for unified workflow",
            "Practical solutions built by creators, for creators"
        ]
    }

@router.get("/organic-strategies")
async def get_organic_growth_strategies():
    """Get comprehensive organic growth strategies"""
    
    strategies = {
        "seo_mastery": {
            "priority": "critical",
            "impact": "high",
            "implementation": "immediate",
            "strategies": [
                {
                    "name": "Keyword Research Excellence",
                    "description": "Deep keyword analysis using YouTube Search Suggest, Google Trends, and competitor research",
                    "tools": ["VidGenius Keyword Analyzer", "YouTube Search Suggest", "Google Trends"],
                    "timeline": "Daily",
                    "expected_impact": "30-50% improvement in discoverability"
                },
                {
                    "name": "Title Optimization Formula",
                    "description": "Data-driven title creation using emotion + keywords + curiosity gaps",
                    "tools": ["VidGenius Title Generator", "A/B Testing Framework"],
                    "timeline": "Every video",
                    "expected_impact": "20-40% CTR improvement"
                },
                {
                    "name": "Description Optimization",
                    "description": "Front-load keywords, add timestamps, include relevant links and calls-to-action",
                    "tools": ["VidGenius SEO Analyzer", "Template Library"],
                    "timeline": "Every video",
                    "expected_impact": "15-25% better search rankings"
                }
            ]
        },
        "cross_platform_domination": {
            "priority": "high",
            "impact": "very_high",
            "implementation": "within_1_week",
            "strategies": [
                {
                    "name": "Content Repurposing System",
                    "description": "Transform one YouTube video into 10+ pieces of content across all platforms",
                    "content_breakdown": [
                        "Instagram Reels: 3-4 highlight clips",
                        "TikTok: 2-3 viral-formatted videos",
                        "Twitter: Thread + video clips",
                        "LinkedIn: Professional insights + video",
                        "YouTube Shorts: 2-3 vertical videos"
                    ],
                    "tools": ["VidGenius Cross-Platform Optimizer"],
                    "expected_impact": "300-500% reach increase"
                },
                {
                    "name": "Platform-Specific Optimization",
                    "description": "Tailor content format, captions, and hashtags for each platform's algorithm",
                    "platform_focus": {
                        "instagram": "Visual aesthetics + Stories engagement",
                        "tiktok": "Trending sounds + Quick hooks", 
                        "twitter": "Real-time engagement + Threads",
                        "linkedin": "Professional value + Industry insights"
                    },
                    "expected_impact": "50-100% engagement per platform"
                }
            ]
        },
        "community_building": {
            "priority": "high", 
            "impact": "long_term_high",
            "implementation": "ongoing",
            "strategies": [
                {
                    "name": "Engagement Rate Maximization",
                    "description": "Strategic comment management and community post optimization",
                    "tactics": [
                        "Respond to comments within 1-2 hours",
                        "Pin engaging questions to boost interaction",
                        "Create community polls and behind-the-scenes content",
                        "Host live Q&A sessions monthly"
                    ],
                    "expected_impact": "200-300% community engagement increase"
                },
                {
                    "name": "Collaboration Network Building",
                    "description": "Strategic partnerships with creators in similar niches",
                    "approach": [
                        "Identify creators with 50%-200% of your subscriber count",
                        "Propose win-win collaboration ideas",
                        "Cross-promote through comments and community posts",
                        "Create collaborative content series"
                    ],
                    "expected_impact": "25-50% subscriber crossover potential"
                }
            ]
        },
        "content_optimization": {
            "priority": "critical",
            "impact": "immediate", 
            "implementation": "every_video",
            "strategies": [
                {
                    "name": "Thumbnail Psychology",
                    "description": "Use psychological triggers for maximum click-through rates",
                    "elements": [
                        "High contrast colors (red, yellow, blue)",
                        "Expressive faces with clear emotions",
                        "Text overlay with key benefit/curiosity",
                        "Consistent branding elements"
                    ],
                    "testing": "A/B test 2-3 versions per video",
                    "expected_impact": "25-75% CTR improvement"
                },
                {
                    "name": "Hook Optimization",
                    "description": "Perfect the first 15 seconds to maximize retention",
                    "formula": [
                        "Seconds 1-3: Strong visual/audio hook",
                        "Seconds 4-8: Clear value proposition", 
                        "Seconds 9-15: Preview of what's coming",
                        "Include pattern interrupt or surprising element"
                    ],
                    "expected_impact": "30-60% retention rate improvement"
                }
            ]
        }
    }
    
    return {
        "success": True,
        "organic_strategies": strategies,
        "implementation_priority": [
            "1. SEO optimization (immediate impact)",
            "2. Thumbnail and title optimization (quick wins)",
            "3. Cross-platform content distribution (scale reach)",
            "4. Community engagement (long-term growth)",
            "5. Collaboration network building (exponential growth)"
        ],
        "success_timeline": {
            "week_1": "SEO and thumbnail optimization implementation",
            "week_2_4": "Cross-platform distribution setup and execution",
            "month_2_3": "Community building and engagement optimization", 
            "month_3_6": "Collaboration network and advanced strategies",
            "month_6_plus": "Sustained growth and optimization refinement"
        }
    }

@router.get("/paid-strategies")
async def get_paid_promotion_strategies():
    """Get comprehensive paid promotion strategies by budget"""
    
    strategies_by_budget = {
        "micro_budget": {
            "monthly_range": "$50-200",
            "recommended_focus": "YouTube Ads + Instagram promotion",
            "strategies": [
                {
                    "platform": "YouTube TrueView Discovery",
                    "budget_allocation": "60%",
                    "strategy": "Target competitor audiences with discovery ads",
                    "expected_results": "200-500 new subscribers per month"
                },
                {
                    "platform": "Instagram Story Ads", 
                    "budget_allocation": "25%",
                    "strategy": "Drive traffic from Instagram to YouTube channel",
                    "expected_results": "1,000-2,000 profile visits per month"
                },
                {
                    "platform": "Google Ads (Search)",
                    "budget_allocation": "15%", 
                    "strategy": "Target branded and competitor keywords",
                    "expected_results": "500-800 additional channel views per month"
                }
            ],
            "roi_expectations": "2-3x return on ad spend within 3 months"
        },
        "small_budget": {
            "monthly_range": "$200-1,000",
            "recommended_focus": "Multi-platform approach with YouTube focus",
            "strategies": [
                {
                    "platform": "YouTube Ads (Multiple formats)",
                    "budget_allocation": "50%",
                    "strategy": "Mix of TrueView In-Stream, Discovery, and Shorts ads",
                    "expected_results": "800-1,500 new subscribers per month"
                },
                {
                    "platform": "Instagram + Facebook Ads",
                    "budget_allocation": "25%",
                    "strategy": "Lookalike audiences and interest targeting",
                    "expected_results": "5,000-10,000 reach with 2-4% engagement"
                },
                {
                    "platform": "TikTok Ads",
                    "budget_allocation": "15%",
                    "strategy": "In-Feed ads with trending content format",
                    "expected_results": "10,000-20,000 video views"
                },
                {
                    "platform": "Influencer Partnerships",
                    "budget_allocation": "10%",
                    "strategy": "Micro-influencer collaborations in niche",
                    "expected_results": "500-1,000 targeted subscribers"
                }
            ],
            "roi_expectations": "3-4x return on ad spend within 2-3 months"
        },
        "medium_budget": {
            "monthly_range": "$1,000-5,000",
            "recommended_focus": "Comprehensive multi-platform domination",
            "strategies": [
                {
                    "platform": "YouTube Ads (Premium campaigns)",
                    "budget_allocation": "40%", 
                    "strategy": "Advanced targeting with custom audiences and remarketing",
                    "expected_results": "2,000-4,000 new subscribers per month"
                },
                {
                    "platform": "Google Ads (Search + Display)",
                    "budget_allocation": "20%",
                    "strategy": "Comprehensive search presence and display remarketing",
                    "expected_results": "15,000-25,000 impressions with 3-5% CTR"
                },
                {
                    "platform": "Social Media Ads (All platforms)",
                    "budget_allocation": "25%",
                    "strategy": "Instagram, Facebook, TikTok, Twitter comprehensive campaigns",
                    "expected_results": "50,000-100,000 total reach across platforms"
                },
                {
                    "platform": "Influencer Partnerships",
                    "budget_allocation": "15%",
                    "strategy": "Mid-tier influencer collaborations and sponsored content",
                    "expected_results": "2,000-5,000 targeted subscribers from partnerships"
                }
            ],
            "roi_expectations": "4-6x return on ad spend within 2 months"
        },
        "large_budget": {
            "monthly_range": "$5,000+",
            "recommended_focus": "Market domination and viral scaling",
            "strategies": [
                {
                    "platform": "YouTube Ads (Full spectrum)",
                    "budget_allocation": "35%",
                    "strategy": "Massive reach campaigns with all ad formats and advanced targeting",
                    "expected_results": "5,000-10,000+ new subscribers per month"
                },
                {
                    "platform": "Google Ads (Enterprise level)",
                    "budget_allocation": "20%",
                    "strategy": "Dominate search results for all relevant keywords",
                    "expected_results": "100,000+ impressions with premium placement"
                },
                {
                    "platform": "Social Media Ads (Premium)",
                    "budget_allocation": "20%",
                    "strategy": "Large-scale campaigns across all platforms with video creative testing",
                    "expected_results": "500,000+ total reach with premium engagement"
                },
                {
                    "platform": "Influencer Marketing",
                    "budget_allocation": "15%",
                    "strategy": "Major influencer partnerships and brand ambassador programs",
                    "expected_results": "10,000-25,000 subscribers from high-profile partnerships"
                },
                {
                    "platform": "PR and Media Buying",
                    "budget_allocation": "10%",
                    "strategy": "Traditional media, podcast sponsorships, industry events",
                    "expected_results": "Brand awareness and authority building"
                }
            ],
            "roi_expectations": "5-8x return on ad spend with long-term brand value"
        }
    }
    
    return {
        "success": True,
        "paid_strategies": strategies_by_budget,
        "platform_recommendations": {
            "youtube_ads": {
                "best_for": "Direct subscriber growth and channel promotion",
                "formats": ["TrueView In-Stream", "TrueView Discovery", "YouTube Shorts Ads", "Bumper Ads"],
                "targeting": "Competitor audiences, interest-based, keyword-based, remarketing"
            },
            "google_ads": {
                "best_for": "Search visibility and brand awareness",
                "formats": ["Search Ads", "Display Ads", "Discovery Ads", "Shopping Ads"],
                "targeting": "Keyword-based, audience-based, placement-based"
            },
            "social_media_ads": {
                "best_for": "Cross-platform reach and engagement",
                "formats": ["Video Ads", "Story Ads", "Feed Ads", "Carousel Ads"],
                "targeting": "Interest-based, lookalike audiences, behavioral targeting"
            }
        },
        "success_metrics": {
            "primary": ["Cost per subscriber", "Return on ad spend (ROAS)", "Subscriber growth rate"],
            "secondary": ["Click-through rate", "View completion rate", "Engagement rate"],
            "long_term": ["Lifetime value of subscriber", "Brand awareness metrics", "Market share growth"]
        }
    }

@router.post("/solve-pain-point")
async def solve_creator_pain_point(pain_point_request: CreatorPainPoint):
    """Get specific VidGenius solution for a creator pain point"""
    
    try:
        pain_point = pain_point_request.pain_point.lower()
        
        # Comprehensive pain point solutions
        solutions_database = {
            "low views": {
                "immediate_solutions": [
                    "Optimize video titles with trending keywords",
                    "Create eye-catching thumbnails with high contrast",
                    "Post during optimal times for your audience",
                    "Use trending hashtags and tags",
                    "Cross-promote on other social platforms"
                ],
                "long_term_strategies": [
                    "Develop a consistent content series",
                    "Build SEO authority in your niche",
                    "Create collaboration networks",
                    "Optimize for YouTube algorithm signals"
                ],
                "vidgenius_tools": [
                    "Real-time keyword research",
                    "Optimal posting time calculator", 
                    "Thumbnail A/B testing",
                    "Cross-platform optimizer",
                    "SEO performance tracker"
                ],
                "expected_timeline": "2-4 weeks for noticeable improvement"
            },
            "slow subscriber growth": {
                "immediate_solutions": [
                    "Add clear subscribe calls-to-action in videos",
                    "Create subscriber-only exclusive content",
                    "Engage actively with comments and community",
                    "Collaborate with similar-sized creators",
                    "Optimize channel trailer and about section"
                ],
                "long_term_strategies": [
                    "Develop a unique value proposition",
                    "Create binge-worthy content series",
                    "Build email list for direct communication",
                    "Establish thought leadership in niche"
                ],
                "vidgenius_tools": [
                    "Subscriber growth optimizer",
                    "Community engagement tracker",
                    "Collaboration opportunity finder",
                    "Content series planner",
                    "Audience retention analyzer"
                ],
                "expected_timeline": "1-3 months for significant growth"
            },
            "content ideas": {
                "immediate_solutions": [
                    "Analyze trending topics in your niche",
                    "Repurpose popular content from other platforms",
                    "Answer frequently asked questions",
                    "Create reaction content to trending videos",
                    "Document your daily process/behind scenes"
                ],
                "long_term_strategies": [
                    "Develop evergreen content pillars",
                    "Create seasonal content calendar",
                    "Build audience feedback loop system",
                    "Establish content research workflow"
                ],
                "vidgenius_tools": [
                    "AI content idea generator",
                    "Trend analysis dashboard", 
                    "Competitor content tracker",
                    "Content calendar planner",
                    "Audience interest analyzer"
                ],
                "expected_timeline": "Immediate - never run out of ideas again"
            },
            "thumbnail creation": {
                "immediate_solutions": [
                    "Use high contrast color combinations",
                    "Include expressive facial expressions",
                    "Add compelling text overlays",
                    "Maintain consistent branding elements",
                    "Study successful thumbnails in your niche"
                ],
                "long_term_strategies": [
                    "Develop thumbnail template system",
                    "A/B test different thumbnail styles",
                    "Build brand-consistent visual identity",
                    "Create thumbnail creation workflow"
                ],
                "vidgenius_tools": [
                    "AI thumbnail generator",
                    "Thumbnail A/B testing platform",
                    "Brand consistency checker",
                    "Performance analytics",
                    "Design template library"
                ],
                "expected_timeline": "Immediate improvement in CTR"
            },
            "monetization": {
                "immediate_solutions": [
                    "Focus on watch time optimization",
                    "Create longer-form valuable content",
                    "Build engaged community for higher RPM",
                    "Diversify revenue streams (sponsorships, products)",
                    "Optimize ad placement and timing"
                ],
                "long_term_strategies": [
                    "Build email list for direct marketing",
                    "Develop digital products and courses",
                    "Create membership/subscription model",
                    "Build affiliate marketing strategy"
                ],
                "vidgenius_tools": [
                    "Monetization readiness checker",
                    "Revenue optimization tracker",
                    "Sponsorship opportunity finder",
                    "Product creation guide",
                    "Audience value calculator"
                ],
                "expected_timeline": "2-6 months for significant revenue"
            }
        }
        
        # Find matching solution
        solution = None
        for key, sol in solutions_database.items():
            if key in pain_point or any(word in pain_point for word in key.split()):
                solution = sol
                break
        
        if not solution:
            # Generic solution for unmatched pain points
            solution = {
                "immediate_solutions": [
                    "Analyze the specific issue with data",
                    "Research what successful creators do differently",
                    "Test small changes and measure results",
                    "Seek feedback from your audience",
                    "Focus on consistency and patience"
                ],
                "long_term_strategies": [
                    "Develop systematic approach to the challenge",
                    "Build expertise through learning and practice", 
                    "Create accountability and measurement systems",
                    "Network with other creators facing similar challenges"
                ],
                "vidgenius_tools": [
                    "Comprehensive analytics dashboard",
                    "AI-powered optimization recommendations",
                    "Creator community access",
                    "Expert consultation booking"
                ],
                "expected_timeline": "Varies based on specific challenge"
            }
        
        return {
            "success": True,
            "pain_point": pain_point_request.pain_point,
            "severity_assessment": pain_point_request.severity,
            "solution": solution,
            "next_steps": [
                "Implement immediate solutions within 24 hours",
                "Set up VidGenius tools for ongoing optimization",
                "Track progress with measurable metrics",
                "Schedule follow-up review in 2 weeks",
                "Scale successful strategies"
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pain point solution error: {str(e)}")

@router.get("/budget-optimizer")
async def optimize_marketing_budget(
    monthly_budget: int = Query(..., description="Monthly marketing budget in USD"),
    primary_goal: MarketingGoalEnum = Query(..., description="Primary marketing goal"),
    content_type: ContentTypeEnum = Query(..., description="Content type")
):
    """Optimize marketing budget allocation based on goals and content type"""
    
    try:
        # Determine budget tier
        budget_tier = BudgetTier.NO_BUDGET
        if monthly_budget >= 5000:
            budget_tier = BudgetTier.LARGE_BUDGET
        elif monthly_budget >= 1000:
            budget_tier = BudgetTier.MEDIUM_BUDGET
        elif monthly_budget >= 200:
            budget_tier = BudgetTier.SMALL_BUDGET
        elif monthly_budget >= 50:
            budget_tier = BudgetTier.MICRO_BUDGET
        
        # Generate optimized allocation
        allocation = {
            "total_budget": monthly_budget,
            "budget_tier": budget_tier.value,
            "primary_goal": primary_goal.value,
            "content_type": content_type.value,
            "optimized_allocation": {}
        }
        
        # Goal-based allocation adjustments
        if primary_goal == MarketingGoalEnum.subscriber_growth:
            allocation["optimized_allocation"] = {
                "youtube_ads": {"amount": int(monthly_budget * 0.45), "percentage": "45%", "focus": "TrueView Discovery ads"},
                "google_ads": {"amount": int(monthly_budget * 0.25), "percentage": "25%", "focus": "Search ads for channel keywords"},
                "social_media": {"amount": int(monthly_budget * 0.20), "percentage": "20%", "focus": "Cross-platform subscriber funneling"},
                "influencer": {"amount": int(monthly_budget * 0.10), "percentage": "10%", "focus": "Collaboration partnerships"}
            }
        elif primary_goal == MarketingGoalEnum.viral_reach:
            allocation["optimized_allocation"] = {
                "social_media": {"amount": int(monthly_budget * 0.40), "percentage": "40%", "focus": "TikTok and Instagram viral campaigns"},
                "youtube_ads": {"amount": int(monthly_budget * 0.35), "percentage": "35%", "focus": "YouTube Shorts promotion"},
                "influencer": {"amount": int(monthly_budget * 0.15), "percentage": "15%", "focus": "Viral challenge partnerships"},
                "content_promotion": {"amount": int(monthly_budget * 0.10), "percentage": "10%", "focus": "Reddit and community promotion"}
            }
        elif primary_goal == MarketingGoalEnum.monetization_focus:
            allocation["optimized_allocation"] = {
                "youtube_ads": {"amount": int(monthly_budget * 0.50), "percentage": "50%", "focus": "High-value audience targeting"},
                "google_ads": {"amount": int(monthly_budget * 0.30), "percentage": "30%", "focus": "Commercial intent keywords"},
                "email_marketing": {"amount": int(monthly_budget * 0.15), "percentage": "15%", "focus": "Lead generation campaigns"},
                "conversion_optimization": {"amount": int(monthly_budget * 0.05), "percentage": "5%", "focus": "Landing page optimization"}
            }
        else:
            # Default balanced allocation
            allocation["optimized_allocation"] = {
                "youtube_ads": {"amount": int(monthly_budget * 0.40), "percentage": "40%", "focus": "Comprehensive YouTube promotion"},
                "social_media": {"amount": int(monthly_budget * 0.25), "percentage": "25%", "focus": "Cross-platform reach"},
                "google_ads": {"amount": int(monthly_budget * 0.20), "percentage": "20%", "focus": "Search visibility"},
                "influencer": {"amount": int(monthly_budget * 0.15), "percentage": "15%", "focus": "Partnership collaborations"}
            }
        
        # Add ROI projections
        allocation["roi_projections"] = {
            "expected_subscribers": int(monthly_budget * 0.8),  # Rough estimate: $1.25 per subscriber
            "expected_views": int(monthly_budget * 25),         # $0.04 per view
            "break_even_timeline": "2-3 months",
            "target_roas": "3:1 minimum"
        }
        
        # Add optimization recommendations
        allocation["optimization_recommendations"] = [
            "Start with 70% of budget on proven platforms",
            "Reserve 30% for testing new channels and audiences",
            "Monitor daily and pause underperforming campaigns",
            "Scale successful campaigns gradually (20% increases)",
            "Review and optimize weekly for best results"
        ]
        
        return {
            "success": True,
            "budget_optimization": allocation
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Budget optimization error: {str(e)}")

@router.get("/success-metrics")
async def get_marketing_success_metrics():
    """Get comprehensive success metrics and KPIs for marketing campaigns"""
    
    metrics = {
        "primary_kpis": {
            "subscriber_growth": {
                "metric": "Monthly subscriber growth rate",
                "target": "20%+ month-over-month growth",
                "tracking": "YouTube Studio Analytics",
                "optimization": "Focus on subscriber-driving content and CTAs"
            },
            "view_performance": {
                "metric": "Average views per video",
                "target": "10% improvement month-over-month",
                "tracking": "YouTube Analytics + VidGenius dashboard",
                "optimization": "SEO optimization and thumbnail testing"
            },
            "engagement_rate": {
                "metric": "Likes + Comments + Shares / Views",
                "target": "8%+ engagement rate",
                "tracking": "Cross-platform analytics",
                "optimization": "Community engagement and interactive content"
            },
            "watch_time": {
                "metric": "Total watch time hours",
                "target": "25%+ increase monthly",
                "tracking": "YouTube Studio",
                "optimization": "Content length optimization and retention hooks"
            }
        },
        "conversion_metrics": {
            "cost_per_subscriber": {
                "metric": "Ad spend / New subscribers",
                "target": "$1.50 or less per subscriber",
                "optimization": "Audience targeting and ad creative testing"
            },
            "return_on_ad_spend": {
                "metric": "Revenue / Ad spend",
                "target": "3:1 ROAS minimum",
                "optimization": "Focus on high-value audience segments"
            },
            "click_through_rate": {
                "metric": "Clicks / Impressions",
                "target": "3%+ for YouTube ads, 1.5%+ for display",
                "optimization": "Ad creative and thumbnail optimization"
            }
        },
        "advanced_metrics": {
            "subscriber_lifetime_value": {
                "metric": "Average revenue per subscriber over time",
                "tracking": "Revenue tracking + subscriber cohort analysis",
                "importance": "Determines maximum customer acquisition cost"
            },
            "content_virality_score": {
                "metric": "Shares + comments + saves / Initial views",
                "tracking": "Cross-platform social listening",
                "importance": "Predicts content's organic reach potential"
            },
            "brand_awareness_lift": {
                "metric": "Brand searches + mentions increase",
                "tracking": "Google Trends + social monitoring tools",
                "importance": "Long-term brand building measurement"
            }
        },
        "tracking_dashboard": {
            "daily_monitoring": [
                "Ad spend and performance",
                "Video upload performance",
                "Community engagement levels",
                "Trending opportunities"
            ],
            "weekly_analysis": [
                "Campaign performance review",
                "Content performance analysis",
                "Competitor activity monitoring",
                "Optimization opportunities identification"
            ],
            "monthly_reporting": [
                "ROI and ROAS calculation",
                "Goal achievement assessment", 
                "Strategy effectiveness review",
                "Next month planning and budget allocation"
            ]
        }
    }
    
    return {
        "success": True,
        "marketing_metrics": metrics,
        "implementation_guide": {
            "setup_time": "2-3 hours for complete tracking setup",
            "tools_needed": ["YouTube Studio", "Google Analytics", "Social Media Insights", "VidGenius Dashboard"],
            "reporting_frequency": "Weekly reviews with monthly deep dives",
            "optimization_cycle": "Test → Measure → Optimize → Scale (weekly cycles)"
        }
    }