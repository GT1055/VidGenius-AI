"""
VidGenius AI - Marketing Plan Generator
Comprehensive organic and paid promotion strategies for YouTube channels and videos
"""

import asyncio
from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime, timedelta
from enum import Enum
import json
import math

from app.core.config import settings
from app.services.sarvam_ai import sarvam_service
from app.services.youtube_data_api import youtube_data_api

class MarketingGoal(Enum):
    BRAND_AWARENESS = "brand_awareness"
    SUBSCRIBER_GROWTH = "subscriber_growth" 
    VIEW_MAXIMIZATION = "view_maximization"
    ENGAGEMENT_BOOST = "engagement_boost"
    MONETIZATION_FOCUS = "monetization_focus"
    VIRAL_REACH = "viral_reach"

class ContentType(Enum):
    MUSIC_VIDEO = "music_video"
    TUTORIAL = "tutorial"
    ENTERTAINMENT = "entertainment"
    EDUCATIONAL = "educational"
    LIFESTYLE = "lifestyle"
    BUSINESS = "business"
    GAMING = "gaming"
    TECH_REVIEW = "tech_review"
    PODCAST = "podcast"

class BudgetTier(Enum):
    NO_BUDGET = "no_budget"          # $0
    MICRO_BUDGET = "micro_budget"    # $50-200/month
    SMALL_BUDGET = "small_budget"    # $200-1000/month  
    MEDIUM_BUDGET = "medium_budget"  # $1000-5000/month
    LARGE_BUDGET = "large_budget"    # $5000+/month

class MarketingPlanGenerator:
    """Comprehensive marketing plan generator for YouTube content"""
    
    def __init__(self):
        self.organic_strategies = self._initialize_organic_strategies()
        self.paid_strategies = self._initialize_paid_strategies()
        self.platform_costs = self._initialize_platform_costs()
        
    def _initialize_organic_strategies(self) -> Dict[str, Any]:
        """Initialize organic marketing strategies"""
        return {
            "seo_optimization": {
                "priority": "high",
                "effort": "medium",
                "timeline": "1-3 months",
                "roi_potential": "high",
                "tactics": [
                    "Keyword research and optimization",
                    "Title and description optimization", 
                    "Tag optimization with trending keywords",
                    "Thumbnail A/B testing",
                    "Video series for topic authority"
                ]
            },
            "cross_platform_promotion": {
                "priority": "high", 
                "effort": "high",
                "timeline": "ongoing",
                "roi_potential": "medium-high",
                "tactics": [
                    "Instagram Reels content adaptation",
                    "TikTok viral content strategy",
                    "Twitter engagement and clips",
                    "LinkedIn professional content",
                    "Reddit community participation"
                ]
            },
            "community_building": {
                "priority": "medium",
                "effort": "high", 
                "timeline": "3-6 months",
                "roi_potential": "high",
                "tactics": [
                    "Consistent engagement with comments",
                    "Community posts and polls",
                    "Live streaming sessions",
                    "Collaboration with similar creators",
                    "Email newsletter for subscribers"
                ]
            },
            "content_optimization": {
                "priority": "high",
                "effort": "medium",
                "timeline": "ongoing", 
                "roi_potential": "high",
                "tactics": [
                    "Analytics-driven content planning",
                    "Optimal posting schedule",
                    "Content series and playlists",
                    "Trend integration and timing",
                    "Value-driven content focus"
                ]
            },
            "influencer_collaboration": {
                "priority": "medium",
                "effort": "medium",
                "timeline": "2-4 months",
                "roi_potential": "medium",
                "tactics": [
                    "Guest appearances on other channels",
                    "Podcast interviews and features",
                    "Cross-promotion partnerships", 
                    "Industry event participation",
                    "Expert roundtable discussions"
                ]
            }
        }
    
    def _initialize_paid_strategies(self) -> Dict[str, Any]:
        """Initialize paid marketing strategies"""
        return {
            "youtube_ads": {
                "platforms": ["youtube"],
                "cost_per_view": 0.05,  # $0.05 average
                "targeting_precision": "high",
                "conversion_rate": 0.08,
                "ad_formats": [
                    "TrueView In-Stream Ads",
                    "TrueView Discovery Ads", 
                    "YouTube Shorts Ads",
                    "Bumper Ads (6 seconds)",
                    "Non-Skippable In-Stream"
                ]
            },
            "google_ads": {
                "platforms": ["google_search", "google_display"],
                "cost_per_click": 1.5,  # $1.50 average
                "targeting_precision": "very_high",
                "conversion_rate": 0.12,
                "ad_formats": [
                    "Search Ads for channel keywords",
                    "Display Ads on relevant websites",
                    "Discovery Ads across Google properties",
                    "Shopping Ads for merchandise"
                ]
            },
            "social_media_ads": {
                "platforms": ["instagram", "facebook", "tiktok", "twitter"],
                "cost_per_click": 0.8,  # $0.80 average
                "targeting_precision": "high", 
                "conversion_rate": 0.06,
                "ad_formats": [
                    "Instagram Story Ads",
                    "Facebook Video Ads",
                    "TikTok Branded Content",
                    "Twitter Promoted Tweets"
                ]
            },
            "influencer_partnerships": {
                "platforms": ["multi_platform"],
                "cost_per_thousand": 50,  # $50 per 1K followers
                "targeting_precision": "medium",
                "conversion_rate": 0.15,
                "partnership_types": [
                    "Sponsored mentions in videos",
                    "Product placement opportunities", 
                    "Cross-channel collaborations",
                    "Sponsored social media posts"
                ]
            },
            "content_promotion": {
                "platforms": ["reddit", "forums", "communities"],
                "cost_per_engagement": 0.25,  # $0.25 average
                "targeting_precision": "medium",
                "conversion_rate": 0.04,
                "promotion_types": [
                    "Reddit promoted posts",
                    "Forum sponsored content",
                    "Discord server partnerships",
                    "Community newsletter features"
                ]
            }
        }
    
    def _initialize_platform_costs(self) -> Dict[str, Any]:
        """Initialize platform-specific advertising costs"""
        return {
            "youtube": {
                "cpm": 5.0,  # Cost per 1000 impressions
                "cpc": 0.15, # Cost per click
                "cpv": 0.05, # Cost per view
                "targeting_options": [
                    "Demographics", "Interests", "Keywords", 
                    "Placements", "Remarketing", "Custom audiences"
                ]
            },
            "instagram": {
                "cpm": 6.5,
                "cpc": 0.95,
                "targeting_options": [
                    "Demographics", "Interests", "Behaviors",
                    "Custom audiences", "Lookalike audiences"
                ]
            },
            "tiktok": {
                "cpm": 8.0,
                "cpc": 1.2,
                "targeting_options": [
                    "Demographics", "Interests", "Behaviors", 
                    "Custom audiences", "Interest targeting"
                ]
            },
            "facebook": {
                "cpm": 4.5,
                "cpc": 0.85,
                "targeting_options": [
                    "Detailed demographics", "Interests", "Behaviors",
                    "Custom audiences", "Lookalike audiences", "Location"
                ]
            }
        }
    
    async def generate_comprehensive_marketing_plan(
        self,
        channel_data: Dict[str, Any],
        content_info: Dict[str, Any],
        marketing_goals: List[MarketingGoal],
        budget_tier: BudgetTier,
        content_type: ContentType,
        timeline_months: int = 3
    ) -> Dict[str, Any]:
        """Generate comprehensive marketing plan with organic and paid strategies"""
        
        try:
            marketing_plan = {
                "channel_analysis": channel_data,
                "content_analysis": content_info,
                "goals": [goal.value for goal in marketing_goals],
                "budget_tier": budget_tier.value,
                "content_type": content_type.value,
                "timeline_months": timeline_months,
                "generated_at": datetime.now().isoformat()
            }
            
            # Generate organic strategy
            organic_plan = await self._generate_organic_strategy(
                channel_data, content_info, marketing_goals, content_type, timeline_months
            )
            marketing_plan["organic_strategy"] = organic_plan
            
            # Generate paid strategy if budget allows
            if budget_tier != BudgetTier.NO_BUDGET:
                paid_plan = await self._generate_paid_strategy(
                    channel_data, content_info, marketing_goals, budget_tier, content_type, timeline_months
                )
                marketing_plan["paid_strategy"] = paid_plan
            else:
                marketing_plan["paid_strategy"] = {
                    "status": "No paid budget allocated",
                    "organic_focus": "Maximizing organic reach and engagement"
                }
            
            # Generate execution timeline
            execution_timeline = self._generate_execution_timeline(
                marketing_plan, timeline_months
            )
            marketing_plan["execution_timeline"] = execution_timeline
            
            # Calculate ROI projections
            roi_projections = self._calculate_roi_projections(
                marketing_plan, channel_data
            )
            marketing_plan["roi_projections"] = roi_projections
            
            # Generate success metrics and KPIs
            success_metrics = self._generate_success_metrics(marketing_goals, content_type)
            marketing_plan["success_metrics"] = success_metrics
            
            return marketing_plan
            
        except Exception as e:
            return {"error": f"Marketing plan generation error: {str(e)}"}
    
    async def _generate_organic_strategy(
        self,
        channel_data: Dict[str, Any],
        content_info: Dict[str, Any], 
        goals: List[MarketingGoal],
        content_type: ContentType,
        timeline_months: int
    ) -> Dict[str, Any]:
        """Generate comprehensive organic marketing strategy"""
        
        organic_strategy = {
            "overview": "Comprehensive organic growth strategy focusing on SEO, cross-platform promotion, and community building",
            "priority_strategies": [],
            "detailed_tactics": {},
            "content_calendar": {},
            "seo_optimization": {},
            "cross_platform_plan": {},
            "community_engagement": {}
        }
        
        # Prioritize strategies based on goals
        strategy_priorities = self._prioritize_organic_strategies(goals, content_type)
        organic_strategy["priority_strategies"] = strategy_priorities
        
        # SEO Optimization Plan
        seo_plan = await self._create_seo_optimization_plan(
            channel_data, content_info, content_type
        )
        organic_strategy["seo_optimization"] = seo_plan
        
        # Cross-platform promotion plan
        cross_platform_plan = await self._create_cross_platform_plan(
            content_info, content_type, goals
        )
        organic_strategy["cross_platform_plan"] = cross_platform_plan
        
        # Community engagement strategy
        community_plan = self._create_community_engagement_plan(
            channel_data, goals, timeline_months
        )
        organic_strategy["community_engagement"] = community_plan
        
        # Content calendar
        content_calendar = self._create_organic_content_calendar(
            content_type, timeline_months
        )
        organic_strategy["content_calendar"] = content_calendar
        
        return organic_strategy
    
    async def _generate_paid_strategy(
        self,
        channel_data: Dict[str, Any],
        content_info: Dict[str, Any],
        goals: List[MarketingGoal], 
        budget_tier: BudgetTier,
        content_type: ContentType,
        timeline_months: int
    ) -> Dict[str, Any]:
        """Generate comprehensive paid marketing strategy"""
        
        budget_amounts = {
            BudgetTier.MICRO_BUDGET: 125,   # $125/month average
            BudgetTier.SMALL_BUDGET: 600,   # $600/month average
            BudgetTier.MEDIUM_BUDGET: 3000, # $3000/month average
            BudgetTier.LARGE_BUDGET: 8000   # $8000/month average
        }
        
        monthly_budget = budget_amounts.get(budget_tier, 0)
        total_budget = monthly_budget * timeline_months
        
        paid_strategy = {
            "overview": f"Strategic paid promotion plan with ${monthly_budget:,}/month budget",
            "total_budget": total_budget,
            "monthly_budget": monthly_budget,
            "budget_allocation": {},
            "platform_strategies": {},
            "ad_campaign_plans": {},
            "targeting_strategies": {},
            "performance_tracking": {}
        }
        
        # Budget allocation across platforms/strategies
        budget_allocation = self._allocate_paid_budget(
            monthly_budget, goals, content_type
        )
        paid_strategy["budget_allocation"] = budget_allocation
        
        # Platform-specific strategies
        platform_strategies = await self._create_platform_ad_strategies(
            budget_allocation, channel_data, content_info, goals
        )
        paid_strategy["platform_strategies"] = platform_strategies
        
        # Campaign planning
        campaign_plans = self._create_ad_campaign_plans(
            budget_allocation, goals, content_type, timeline_months
        )
        paid_strategy["ad_campaign_plans"] = campaign_plans
        
        # Targeting strategies
        targeting_strategies = self._create_targeting_strategies(
            channel_data, content_type, goals
        )
        paid_strategy["targeting_strategies"] = targeting_strategies
        
        # Performance tracking setup
        tracking_setup = self._create_performance_tracking_setup(goals)
        paid_strategy["performance_tracking"] = tracking_setup
        
        return paid_strategy
    
    def _prioritize_organic_strategies(
        self, 
        goals: List[MarketingGoal], 
        content_type: ContentType
    ) -> List[Dict[str, str]]:
        """Prioritize organic strategies based on goals and content type"""
        
        strategy_scores = {}
        
        # Base scoring for each strategy
        for strategy_name, strategy_info in self.organic_strategies.items():
            score = 0
            
            # Goal alignment scoring
            for goal in goals:
                if goal in [MarketingGoal.SUBSCRIBER_GROWTH, MarketingGoal.BRAND_AWARENESS]:
                    if strategy_name in ["seo_optimization", "cross_platform_promotion"]:
                        score += 3
                elif goal in [MarketingGoal.ENGAGEMENT_BOOST, MarketingGoal.VIRAL_REACH]:
                    if strategy_name in ["community_building", "content_optimization"]:
                        score += 3
                elif goal == MarketingGoal.MONETIZATION_FOCUS:
                    if strategy_name in ["seo_optimization", "influencer_collaboration"]:
                        score += 2
            
            # Content type alignment
            if content_type in [ContentType.MUSIC_VIDEO, ContentType.ENTERTAINMENT]:
                if strategy_name == "cross_platform_promotion":
                    score += 2
            elif content_type in [ContentType.EDUCATIONAL, ContentType.TUTORIAL]:
                if strategy_name == "seo_optimization":
                    score += 2
            
            # ROI potential scoring
            roi_multiplier = {"high": 3, "medium-high": 2.5, "medium": 2, "low": 1}
            score += roi_multiplier.get(strategy_info["roi_potential"], 1)
            
            strategy_scores[strategy_name] = score
        
        # Sort by score and return prioritized list
        sorted_strategies = sorted(
            strategy_scores.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        return [
            {
                "strategy": name,
                "priority_score": score,
                "priority_level": "high" if score >= 8 else "medium" if score >= 5 else "low",
                "description": self.organic_strategies[name]["tactics"][0]
            }
            for name, score in sorted_strategies[:5]
        ]
    
    async def _create_seo_optimization_plan(
        self,
        channel_data: Dict[str, Any],
        content_info: Dict[str, Any],
        content_type: ContentType
    ) -> Dict[str, Any]:
        """Create detailed SEO optimization plan"""
        
        return {
            "keyword_strategy": {
                "primary_keywords": await self._generate_primary_keywords(content_info, content_type),
                "long_tail_keywords": await self._generate_long_tail_keywords(content_info),
                "trending_keywords": await self._get_trending_keywords(content_type),
                "competitor_keywords": "Analyze top 5 competitors' keyword strategies"
            },
            "content_optimization": {
                "title_optimization": [
                    "Include primary keyword in first 60 characters",
                    "Add numbers or power words for higher CTR",
                    "Test emotional triggers and curiosity gaps",
                    "Keep under 60 characters for full visibility"
                ],
                "description_optimization": [
                    "Include primary keywords in first 125 characters",
                    "Add clear value proposition and video overview",
                    "Include relevant hashtags and calls-to-action",
                    "Add timestamps for longer content"
                ],
                "tag_optimization": [
                    "Use mix of broad and specific tags",
                    "Include variations of primary keywords", 
                    "Add trending tags relevant to content",
                    "Maximum 10-12 tags for optimal performance"
                ]
            },
            "thumbnail_strategy": {
                "design_elements": [
                    "High contrast colors for better visibility",
                    "Clear, readable text overlays", 
                    "Expressive faces or compelling visuals",
                    "Consistent branding across all thumbnails"
                ],
                "a_b_testing": [
                    "Test different color schemes",
                    "Compare text vs. no-text versions",
                    "Test different facial expressions",
                    "Analyze click-through rates weekly"
                ]
            },
            "technical_seo": {
                "video_structure": [
                    "Add detailed captions/subtitles",
                    "Include chapter markers for long content",
                    "Use custom thumbnails consistently",
                    "Optimize video file names before upload"
                ],
                "playlist_optimization": [
                    "Create topic-specific playlists",
                    "Use keyword-rich playlist titles",
                    "Add compelling playlist descriptions",
                    "Cross-link related content"
                ]
            }
        }
    
    async def _generate_primary_keywords(
        self, 
        content_info: Dict[str, Any], 
        content_type: ContentType
    ) -> List[str]:
        """Generate primary keywords for content"""
        
        content_title = content_info.get("title", "")
        content_description = content_info.get("description", "")
        
        # Use AI to generate relevant keywords
        keyword_prompt = f"""
        Generate 5 primary SEO keywords for this YouTube {content_type.value} content:
        Title: {content_title}
        Description: {content_description[:300]}
        
        Focus on high-volume, medium-competition keywords that are specific to the content.
        Return as comma-separated list.
        """
        
        try:
            keyword_response = await sarvam_service.generate_multilingual_titles(
                keyword_prompt, languages=["english"], count=5
            )
            keywords = keyword_response.get("content", "").split(",")
            return [k.strip() for k in keywords if k.strip()][:5]
        except:
            # Fallback keywords based on content type
            fallback_keywords = {
                ContentType.MUSIC_VIDEO: ["music video", "new song", "official video", "music", "artist"],
                ContentType.TUTORIAL: ["how to", "tutorial", "guide", "step by step", "learn"],
                ContentType.EDUCATIONAL: ["education", "learn", "explained", "knowledge", "facts"],
                ContentType.ENTERTAINMENT: ["funny", "entertainment", "viral", "comedy", "fun"],
                ContentType.GAMING: ["gaming", "gameplay", "game review", "gaming tips", "games"]
            }
            return fallback_keywords.get(content_type, ["video", "content", "youtube"])
    
    async def _generate_long_tail_keywords(self, content_info: Dict[str, Any]) -> List[str]:
        """Generate long-tail keywords for content"""
        
        # Generate specific, longer keyword phrases
        return [
            "how to " + content_info.get("title", "").lower(),
            content_info.get("title", "").lower() + " tutorial",
            content_info.get("title", "").lower() + " guide", 
            "best " + content_info.get("title", "").lower(),
            content_info.get("title", "").lower() + " tips and tricks"
        ][:5]
    
    async def _get_trending_keywords(self, content_type: ContentType) -> List[str]:
        """Get currently trending keywords for content type"""
        
        trending_keywords = {
            ContentType.MUSIC_VIDEO: ["viral music", "trending song", "new release", "music 2024"],
            ContentType.TUTORIAL: ["quick tutorial", "easy guide", "beginner tutorial", "step by step"],
            ContentType.EDUCATIONAL: ["explained simply", "everything you need to know", "complete guide"],
            ContentType.ENTERTAINMENT: ["viral video", "trending now", "must watch", "gone viral"],
            ContentType.GAMING: ["gameplay 2024", "gaming highlights", "best moments", "gaming review"]
        }
        
        return trending_keywords.get(content_type, ["trending", "viral", "popular", "2024"])
    
    async def _create_cross_platform_plan(
        self,
        content_info: Dict[str, Any],
        content_type: ContentType,
        goals: List[MarketingGoal]
    ) -> Dict[str, Any]:
        """Create cross-platform promotion plan"""
        
        return {
            "platform_strategy": {
                "instagram": {
                    "content_formats": ["Reels", "Stories", "Posts", "IGTV"],
                    "posting_frequency": "Daily",
                    "optimal_times": ["11:00", "14:00", "17:00"],
                    "hashtag_strategy": "Mix of trending and niche hashtags",
                    "content_adaptation": "15-30 second video clips with engaging captions"
                },
                "tiktok": {
                    "content_formats": ["Short videos", "Trending challenges"],
                    "posting_frequency": "2-3 times daily",
                    "optimal_times": ["06:00", "10:00", "19:00"],
                    "hashtag_strategy": "Trending hashtags + niche tags",
                    "content_adaptation": "Quick, engaging hooks with trending audio"
                },
                "twitter": {
                    "content_formats": ["Video clips", "Thread summaries", "Behind scenes"],
                    "posting_frequency": "3-5 tweets daily",
                    "optimal_times": ["09:00", "12:00", "15:00", "18:00"],
                    "hashtag_strategy": "Relevant trending hashtags",
                    "content_adaptation": "Key insights and clips with engaging threads"
                },
                "linkedin": {
                    "content_formats": ["Professional insights", "Industry content"],
                    "posting_frequency": "3-4 times weekly",
                    "optimal_times": ["08:00", "12:00", "17:00"],
                    "hashtag_strategy": "Professional and industry hashtags",
                    "content_adaptation": "Business insights and professional value"
                }
            },
            "cross_promotion_tactics": [
                "Teaser content on Instagram Stories linking to YouTube",
                "TikTok videos driving traffic to full YouTube content",
                "Twitter threads summarizing key video points",
                "LinkedIn articles with embedded YouTube videos",
                "Cross-platform contest and engagement campaigns"
            ],
            "content_repurposing": {
                "video_clips": "Create 15-30 second highlights for social media",
                "quote_cards": "Extract key quotes as shareable graphics",
                "behind_scenes": "Share creation process across platforms",
                "polls_questions": "Use interactive content to drive engagement",
                "carousel_posts": "Break down complex topics into slides"
            }
        }
    
    def _create_community_engagement_plan(
        self,
        channel_data: Dict[str, Any],
        goals: List[MarketingGoal],
        timeline_months: int
    ) -> Dict[str, Any]:
        """Create community engagement strategy"""
        
        return {
            "engagement_tactics": {
                "comment_management": {
                    "response_time": "Within 2 hours during active hours",
                    "engagement_rate": "Respond to top 20% of comments",
                    "community_guidelines": "Pin community rules and expectations",
                    "featured_responses": "Heart valuable comments and pin important ones"
                },
                "community_posts": {
                    "frequency": "3-4 times weekly",
                    "content_types": ["Polls", "Images", "Videos", "Text updates"],
                    "engagement_hooks": ["Questions", "Behind scenes", "Previews", "Polls"],
                    "timing": "Post during peak audience activity hours"
                },
                "live_streaming": {
                    "frequency": f"Weekly live sessions for {timeline_months} months",
                    "formats": ["Q&A sessions", "Behind scenes", "Live tutorials", "Community chat"],
                    "promotion": "Announce 24-48 hours in advance across platforms",
                    "interaction": "Use live chat, polls, and direct questions"
                }
            },
            "collaboration_opportunities": {
                "creator_collaborations": [
                    "Guest appearances on similar channels",
                    "Collaborative content creation",
                    "Cross-promotion partnerships",
                    "Joint live streaming sessions"
                ],
                "audience_participation": [
                    "User-generated content campaigns",
                    "Subscriber milestone celebrations", 
                    "Community challenges and contests",
                    "Featured subscriber spotlights"
                ]
            },
            "retention_strategies": [
                "Consistent upload schedule communication",
                "Exclusive content for subscribers",
                "Early access to new content",
                "Behind-the-scenes exclusive content",
                "Personal updates and channel news"
            ]
        }
    
    def _create_organic_content_calendar(
        self,
        content_type: ContentType,
        timeline_months: int
    ) -> Dict[str, Any]:
        """Create organic content calendar"""
        
        weekly_schedule = {
            "monday": "Main content upload + cross-platform promotion",
            "tuesday": "Community engagement + Instagram content",
            "wednesday": "TikTok content + Twitter engagement",
            "thursday": "YouTube Shorts + story content",
            "friday": "Collaboration content + community posts", 
            "saturday": "Behind-scenes content + live streaming",
            "sunday": "Content planning + audience analysis"
        }
        
        monthly_campaigns = []
        for month in range(timeline_months):
            monthly_campaigns.append({
                "month": month + 1,
                "theme": f"Month {month + 1} Growth Campaign",
                "focus": "Subscriber growth and engagement",
                "special_content": [
                    "Subscriber milestone celebration",
                    "Behind-the-scenes documentary",
                    "Community Q&A session",
                    "Collaboration announcement"
                ]
            })
        
        return {
            "weekly_schedule": weekly_schedule,
            "monthly_campaigns": monthly_campaigns,
            "content_pillars": [
                "Educational/Value content (40%)",
                "Entertainment content (30%)",
                "Behind-the-scenes content (20%)", 
                "Community interaction content (10%)"
            ],
            "special_events": [
                "Subscriber milestone celebrations",
                "Holiday-themed content",
                "Trending topic integration",
                "Industry event coverage"
            ]
        }
    
    def _allocate_paid_budget(
        self,
        monthly_budget: int,
        goals: List[MarketingGoal],
        content_type: ContentType
    ) -> Dict[str, Any]:
        """Allocate paid budget across different strategies"""
        
        allocation_percentages = {
            "youtube_ads": 0.4,        # 40% - Primary platform
            "google_ads": 0.25,        # 25% - Search visibility  
            "social_media_ads": 0.2,   # 20% - Cross-platform reach
            "influencer_partnerships": 0.1,  # 10% - Collaboration
            "content_promotion": 0.05  # 5% - Community promotion
        }
        
        # Adjust allocation based on goals
        if MarketingGoal.VIRAL_REACH in goals:
            allocation_percentages["social_media_ads"] += 0.1
            allocation_percentages["youtube_ads"] -= 0.1
        
        if MarketingGoal.SUBSCRIBER_GROWTH in goals:
            allocation_percentages["youtube_ads"] += 0.1
            allocation_percentages["content_promotion"] -= 0.05
        
        # Calculate actual budget amounts
        budget_allocation = {}
        for strategy, percentage in allocation_percentages.items():
            budget_allocation[strategy] = {
                "monthly_budget": int(monthly_budget * percentage),
                "percentage": f"{percentage * 100:.0f}%",
                "daily_budget": int((monthly_budget * percentage) / 30)
            }
        
        return budget_allocation
    
    async def _create_platform_ad_strategies(
        self,
        budget_allocation: Dict[str, Any],
        channel_data: Dict[str, Any],
        content_info: Dict[str, Any],
        goals: List[MarketingGoal]
    ) -> Dict[str, Any]:
        """Create platform-specific advertising strategies"""
        
        strategies = {}
        
        # YouTube Ads Strategy
        if "youtube_ads" in budget_allocation:
            strategies["youtube_ads"] = {
                "campaign_types": [
                    "TrueView In-Stream (Skippable ads before videos)",
                    "TrueView Discovery (Promoted videos in search/sidebar)",
                    "YouTube Shorts Ads (Vertical video ads)",
                    "Bumper Ads (6-second non-skippable)"
                ],
                "targeting": [
                    "Similar audiences to competitors",
                    "Interest-based targeting",
                    "Keyword targeting",
                    "Demographic targeting",
                    "Remarketing to channel visitors"
                ],
                "ad_content": [
                    "Compelling video hooks in first 5 seconds",
                    "Clear value proposition",
                    "Strong call-to-action",
                    "Professional video quality"
                ],
                "budget_distribution": {
                    "discovery_ads": "50%",
                    "in_stream_ads": "30%", 
                    "shorts_ads": "20%"
                }
            }
        
        # Google Ads Strategy
        if "google_ads" in budget_allocation:
            strategies["google_ads"] = {
                "campaign_types": [
                    "Search Ads for channel-related keywords",
                    "Display Ads on relevant websites",
                    "Discovery Ads across Google properties"
                ],
                "keyword_targeting": await self._generate_primary_keywords(content_info, ContentType.MUSIC_VIDEO),
                "ad_copy": [
                    "Attention-grabbing headlines",
                    "Clear value propositions",
                    "Relevant ad extensions",
                    "Mobile-optimized content"
                ]
            }
        
        # Social Media Ads Strategy
        if "social_media_ads" in budget_allocation:
            strategies["social_media_ads"] = {
                "instagram_ads": {
                    "formats": ["Story Ads", "Reels Ads", "Feed Video Ads"],
                    "targeting": "Interest and behavior-based",
                    "content": "Vertical video content with captions"
                },
                "tiktok_ads": {
                    "formats": ["In-Feed Ads", "Branded Hashtag Challenge", "TopView"],
                    "targeting": "Interest and demographic targeting",
                    "content": "Native, entertaining video content"
                },
                "facebook_ads": {
                    "formats": ["Video Ads", "Carousel Ads", "Collection Ads"],
                    "targeting": "Lookalike audiences and interests",
                    "content": "Engaging video with clear CTAs"
                }
            }
        
        return strategies
    
    def _create_ad_campaign_plans(
        self,
        budget_allocation: Dict[str, Any],
        goals: List[MarketingGoal],
        content_type: ContentType,
        timeline_months: int
    ) -> List[Dict[str, Any]]:
        """Create detailed ad campaign plans"""
        
        campaigns = []
        
        # Launch Campaign (Month 1)
        campaigns.append({
            "campaign_name": "Channel Launch & Awareness",
            "timeline": "Month 1",
            "objective": "Brand awareness and initial subscriber growth",
            "platforms": ["YouTube", "Instagram", "TikTok"],
            "budget": sum([budget_allocation[key]["monthly_budget"] for key in budget_allocation.keys()]) * 0.4,
            "target_metrics": {
                "impressions": "100,000+",
                "video_views": "10,000+",
                "channel_visits": "2,000+",
                "subscribers": "500+"
            },
            "campaign_structure": [
                "Awareness campaigns on all platforms",
                "Retargeting website/channel visitors", 
                "Interest-based targeting for new audiences",
                "Competitor audience targeting"
            ]
        })
        
        # Growth Campaign (Month 2)
        campaigns.append({
            "campaign_name": "Subscriber Growth & Engagement",
            "timeline": "Month 2",
            "objective": "Maximize subscriber growth and engagement",
            "platforms": ["YouTube", "Google Ads"],
            "budget": sum([budget_allocation[key]["monthly_budget"] for key in budget_allocation.keys()]) * 0.35,
            "target_metrics": {
                "subscribers": "1,000+",
                "video_completion_rate": "60%+",
                "engagement_rate": "8%+",
                "watch_time": "5,000+ hours"
            },
            "campaign_structure": [
                "YouTube Discovery ads for subscriber growth",
                "Google Search ads for channel keywords",
                "Lookalike audience campaigns",
                "High-performing content promotion"
            ]
        })
        
        # Optimization Campaign (Month 3+)
        if timeline_months >= 3:
            campaigns.append({
                "campaign_name": "Performance Optimization & Scale",
                "timeline": f"Month 3-{timeline_months}",
                "objective": "Optimize best-performing campaigns and scale",
                "platforms": ["All platforms based on performance"],
                "budget": sum([budget_allocation[key]["monthly_budget"] for key in budget_allocation.keys()]) * 0.25,
                "target_metrics": {
                    "cost_per_subscriber": "Reduce by 30%",
                    "return_on_ad_spend": "3:1 minimum",
                    "subscriber_growth_rate": "20%+ monthly",
                    "video_performance": "Top 10% in category"
                },
                "campaign_structure": [
                    "Scale best-performing ad sets",
                    "A/B test new creatives and audiences",
                    "Implement advanced bidding strategies",
                    "Cross-platform remarketing campaigns"
                ]
            })
        
        return campaigns
    
    def _create_targeting_strategies(
        self,
        channel_data: Dict[str, Any],
        content_type: ContentType,
        goals: List[MarketingGoal]
    ) -> Dict[str, Any]:
        """Create comprehensive targeting strategies"""
        
        return {
            "audience_segments": {
                "primary_audience": {
                    "demographics": "Ages 18-45, interests in " + content_type.value,
                    "psychographics": "Early adopters, content consumers, engaged users",
                    "behaviors": "Active on social media, watches similar content",
                    "size": "Broad targeting for awareness"
                },
                "lookalike_audience": {
                    "source": "Current subscriber base",
                    "similarity": "1-3% lookalike for quality",
                    "expansion": "5-10% lookalike for scale",
                    "refresh_frequency": "Monthly updates"
                },
                "remarketing_audience": {
                    "channel_visitors": "People who visited channel in last 30 days",
                    "video_viewers": "People who watched 25%+ of videos",
                    "engaged_users": "People who liked, commented, or subscribed",
                    "cross_platform": "Users from other social platforms"
                }
            },
            "keyword_targeting": {
                "broad_keywords": ["Content category keywords", "Industry terms"],
                "specific_keywords": ["Channel name", "Video titles", "Related topics"],
                "competitor_keywords": ["Competitor channel names", "Similar content"],
                "negative_keywords": ["Irrelevant terms", "Brand competitors"]
            },
            "interest_targeting": {
                "primary_interests": [f"{content_type.value} content", "YouTube creators", "Online entertainment"],
                "related_interests": ["Social media", "Content creation", "Digital entertainment"],
                "behavioral_interests": ["Frequent YouTube users", "Social media engagers"],
                "exclude_interests": ["Unrelated categories", "Competing interests"]
            },
            "placement_targeting": {
                "youtube_placements": ["Competitor channels", "Similar content", "Category leaders"],
                "website_placements": ["Relevant blogs", "Industry websites", "Entertainment sites"],
                "app_placements": ["Music apps", "Video apps", "Social media apps"],
                "exclusions": ["Inappropriate content", "Low-quality sites"]
            }
        }
    
    def _create_performance_tracking_setup(self, goals: List[MarketingGoal]) -> Dict[str, Any]:
        """Create performance tracking and measurement setup"""
        
        return {
            "kpi_dashboard": {
                "primary_metrics": [
                    "Subscriber growth rate",
                    "Video view count",
                    "Watch time hours",
                    "Engagement rate (likes, comments, shares)",
                    "Click-through rate (CTR)"
                ],
                "conversion_metrics": [
                    "Cost per subscriber",
                    "Cost per video view", 
                    "Return on ad spend (ROAS)",
                    "Lifetime value of subscriber",
                    "Conversion rate from visitor to subscriber"
                ],
                "engagement_metrics": [
                    "Average view duration",
                    "Comment response rate",
                    "Social media engagement",
                    "Cross-platform traffic",
                    "Community growth rate"
                ]
            },
            "tracking_tools": {
                "youtube_analytics": "Built-in YouTube Studio analytics",
                "google_analytics": "GA4 setup for website and traffic analysis",
                "social_media_insights": "Native platform analytics (Instagram, TikTok, etc.)",
                "third_party_tools": "VidIQ, TubeBuddy, or similar tools for advanced analytics",
                "custom_tracking": "UTM parameters for campaign attribution"
            },
            "reporting_schedule": {
                "daily": "Monitor ad spend and basic metrics",
                "weekly": "Comprehensive performance review and optimization",
                "monthly": "ROI analysis and strategy adjustments",
                "quarterly": "Complete campaign review and planning"
            },
            "optimization_triggers": {
                "pause_campaigns": "If cost per subscriber exceeds target by 50%",
                "scale_campaigns": "If ROAS exceeds 3:1 consistently",
                "adjust_targeting": "If CTR drops below 2% for 3 consecutive days",
                "creative_refresh": "If ad frequency exceeds 3 impressions per user"
            }
        }
    
    def _generate_execution_timeline(
        self,
        marketing_plan: Dict[str, Any],
        timeline_months: int
    ) -> Dict[str, Any]:
        """Generate detailed execution timeline"""
        
        timeline = {
            "overview": f"{timeline_months}-month comprehensive marketing execution plan",
            "phases": []
        }
        
        # Phase 1: Setup and Launch (Month 1)
        phase1 = {
            "phase": "Setup & Launch",
            "duration": "Month 1",
            "focus": "Foundation building and campaign launch",
            "organic_tasks": [
                "Complete SEO optimization of existing content",
                "Set up cross-platform profiles and branding",
                "Create content calendar and posting schedule",
                "Begin community engagement strategy",
                "Establish posting routine and consistency"
            ],
            "paid_tasks": [
                "Set up advertising accounts and tracking",
                "Create initial ad campaigns and creatives",
                "Launch awareness campaigns across platforms",
                "Implement conversion tracking and analytics",
                "Begin audience testing and optimization"
            ],
            "key_deliverables": [
                "All platforms optimized and active",
                "First month content calendar executed",
                "Initial ad campaigns launched",
                "Baseline metrics established",
                "Community engagement initiated"
            ]
        }
        timeline["phases"].append(phase1)
        
        # Phase 2: Growth and Optimization (Month 2+)
        for month in range(2, timeline_months + 1):
            phase = {
                "phase": f"Growth & Optimization",
                "duration": f"Month {month}",
                "focus": "Scale successful strategies and optimize performance",
                "organic_tasks": [
                    "Execute content calendar with optimizations",
                    "Scale cross-platform promotion activities",
                    "Deepen community engagement initiatives",
                    "Implement learnings from previous month",
                    "Collaborate with other creators/influencers"
                ],
                "paid_tasks": [
                    "Optimize campaigns based on performance data",
                    "Scale best-performing ad sets and audiences",
                    "Test new creative variations and formats",
                    "Expand to additional platforms if profitable",
                    "Refine targeting based on conversion data"
                ],
                "key_deliverables": [
                    f"Month {month} growth targets achieved",
                    "Optimized campaigns with improved ROI",
                    "Expanded content distribution",
                    "Enhanced community engagement",
                    "Performance data analysis and insights"
                ]
            }
            timeline["phases"].append(phase)
        
        return timeline
    
    def _calculate_roi_projections(
        self,
        marketing_plan: Dict[str, Any],
        channel_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate ROI projections for marketing plan"""
        
        current_subscribers = channel_data.get("subscriber_count", 1000)
        current_monthly_views = channel_data.get("monthly_views", 10000)
        
        # Organic growth projections
        organic_growth = {
            "subscriber_growth": {
                "month_1": int(current_subscribers * 1.15),  # 15% growth
                "month_2": int(current_subscribers * 1.32),  # 32% cumulative
                "month_3": int(current_subscribers * 1.52),  # 52% cumulative
                "factors": "SEO optimization, cross-platform promotion, community building"
            },
            "view_growth": {
                "month_1": int(current_monthly_views * 1.25),  # 25% growth
                "month_2": int(current_monthly_views * 1.58),  # 58% cumulative
                "month_3": int(current_monthly_views * 1.95),  # 95% cumulative
                "factors": "Better content optimization, increased reach, viral potential"
            }
        }
        
        # Paid campaign projections
        paid_projections = {}
        if "paid_strategy" in marketing_plan and "total_budget" in marketing_plan["paid_strategy"]:
            total_budget = marketing_plan["paid_strategy"]["total_budget"]
            
            paid_projections = {
                "investment": total_budget,
                "projected_subscribers": int(total_budget * 0.5),  # $2 per subscriber average
                "projected_views": int(total_budget * 20),        # $0.05 per view average
                "estimated_revenue": int(total_budget * 1.5),     # 1.5x ROAS target
                "break_even_timeline": "Month 2-3",
                "roi_percentage": "50% minimum target"
            }
        
        return {
            "organic_projections": organic_growth,
            "paid_projections": paid_projections,
            "combined_impact": {
                "total_subscriber_growth": "75-100% increase in 3 months",
                "total_view_growth": "150-200% increase in 3 months",
                "engagement_improvement": "40-60% increase across platforms",
                "brand_awareness": "300-500% increase in reach and impressions"
            },
            "success_indicators": [
                "Consistent month-over-month subscriber growth",
                "Improved video performance metrics",
                "Increased cross-platform engagement",
                "Positive return on advertising spend",
                "Growing organic reach and discoverability"
            ]
        }
    
    def _generate_success_metrics(
        self, 
        goals: List[MarketingGoal], 
        content_type: ContentType
    ) -> Dict[str, Any]:
        """Generate success metrics and KPIs"""
        
        metrics = {
            "primary_kpis": [],
            "secondary_kpis": [],
            "tracking_frequency": "Weekly",
            "success_benchmarks": {}
        }
        
        # Goal-based KPIs
        for goal in goals:
            if goal == MarketingGoal.SUBSCRIBER_GROWTH:
                metrics["primary_kpis"].extend(["Monthly subscriber growth rate", "Subscriber retention rate"])
                metrics["success_benchmarks"]["subscriber_growth"] = "20%+ monthly growth"
                
            elif goal == MarketingGoal.VIEW_MAXIMIZATION:
                metrics["primary_kpis"].extend(["Monthly video views", "Average views per video"])
                metrics["success_benchmarks"]["view_growth"] = "50%+ increase in monthly views"
                
            elif goal == MarketingGoal.ENGAGEMENT_BOOST:
                metrics["primary_kpis"].extend(["Engagement rate", "Comments per video"])
                metrics["success_benchmarks"]["engagement"] = "8%+ engagement rate"
                
            elif goal == MarketingGoal.BRAND_AWARENESS:
                metrics["primary_kpis"].extend(["Brand mention tracking", "Cross-platform reach"])
                metrics["success_benchmarks"]["awareness"] = "3x increase in brand mentions"
                
            elif goal == MarketingGoal.MONETIZATION_FOCUS:
                metrics["primary_kpis"].extend(["Revenue per subscriber", "Conversion rate"])
                metrics["success_benchmarks"]["monetization"] = "10%+ conversion rate"
        
        # Secondary KPIs
        metrics["secondary_kpis"] = [
            "Click-through rate (CTR)",
            "Watch time per video",
            "Social media followers growth",
            "Website traffic from YouTube",
            "Email list growth rate",
            "Community engagement score"
        ]
        
        return metrics

# Create service instance
marketing_plan_generator = MarketingPlanGenerator()