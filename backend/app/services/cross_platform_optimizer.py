"""
VidGenius AI - Cross-Platform Distribution & Optimization
Instagram/TikTok optimization with AI-powered content adaptation
"""

import asyncio
import httpx
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
from enum import Enum
import json
import math
import re

from app.core.config import settings
from app.services.sarvam_ai import sarvam_service

class PlatformType(Enum):
    INSTAGRAM_REELS = "instagram_reels"
    INSTAGRAM_POST = "instagram_post"
    INSTAGRAM_STORY = "instagram_story"
    TIKTOK = "tiktok"
    YOUTUBE_SHORTS = "youtube_shorts"

class ContentFormat(Enum):
    VERTICAL_VIDEO = "vertical_video"  # 9:16
    SQUARE_VIDEO = "square_video"      # 1:1
    HORIZONTAL_VIDEO = "horizontal_video"  # 16:9
    STORY_VIDEO = "story_video"        # 9:16 with story features

class OptimizationStrategy(Enum):
    VIRAL_FOCUSED = "viral_focused"
    ENGAGEMENT_FOCUSED = "engagement_focused"
    EDUCATIONAL_FOCUSED = "educational_focused"
    BRAND_AWARENESS = "brand_awareness"

class CrossPlatformOptimizer:
    """Cross-platform content optimization and distribution engine"""
    
    def __init__(self):
        self.platform_specs = self._initialize_platform_specs()
        self.trend_data = {}
        self.hashtag_performance = {}
        
    def _initialize_platform_specs(self) -> Dict[str, Any]:
        """Initialize platform-specific requirements and best practices"""
        return {
            "instagram_reels": {
                "max_duration": 90,
                "optimal_duration": 30,
                "aspect_ratio": "9:16",
                "max_hashtags": 30,
                "optimal_hashtags": 7,
                "peak_posting_times": ["11:00", "13:00", "17:00", "19:00"],
                "content_hooks": ["trending_audio", "quick_transitions", "text_overlays"],
                "algorithm_factors": ["completion_rate", "shares", "saves", "comments"]
            },
            "instagram_post": {
                "max_duration": 60,
                "optimal_duration": 15,
                "aspect_ratio": "1:1",
                "max_hashtags": 30,
                "optimal_hashtags": 11,
                "peak_posting_times": ["11:00", "13:00", "17:00"],
                "content_hooks": ["carousel_posts", "story_polls", "user_generated_content"],
                "algorithm_factors": ["likes", "comments", "shares", "profile_visits"]
            },
            "instagram_story": {
                "max_duration": 15,
                "optimal_duration": 7,
                "aspect_ratio": "9:16",
                "max_hashtags": 10,
                "optimal_hashtags": 5,
                "peak_posting_times": ["9:00", "12:00", "18:00", "21:00"],
                "content_hooks": ["polls", "questions", "stickers", "links"],
                "algorithm_factors": ["completion_rate", "replies", "story_interactions"]
            },
            "tiktok": {
                "max_duration": 180,
                "optimal_duration": 15,
                "aspect_ratio": "9:16",
                "max_hashtags": 100,
                "optimal_hashtags": 5,
                "peak_posting_times": ["6:00", "10:00", "16:00", "19:00"],
                "content_hooks": ["trending_sounds", "challenges", "duets", "effects"],
                "algorithm_factors": ["completion_rate", "likes", "shares", "comments", "watch_time"]
            },
            "youtube_shorts": {
                "max_duration": 60,
                "optimal_duration": 30,
                "aspect_ratio": "9:16",
                "max_hashtags": 15,
                "optimal_hashtags": 3,
                "peak_posting_times": ["14:00", "17:00", "20:00"],
                "content_hooks": ["trending_topics", "quick_tutorials", "behind_scenes"],
                "algorithm_factors": ["watch_time", "likes", "comments", "subscribers"]
            }
        }
    
    async def optimize_content_for_platform(
        self, 
        content: Dict[str, Any], 
        target_platform: PlatformType,
        optimization_strategy: OptimizationStrategy = OptimizationStrategy.ENGAGEMENT_FOCUSED
    ) -> Dict[str, Any]:
        """Optimize content for specific platform requirements"""
        
        try:
            platform_key = target_platform.value
            platform_specs = self.platform_specs[platform_key]
            
            # Original content analysis
            original_title = content.get("title", "")
            original_description = content.get("description", "")
            original_tags = content.get("tags", [])
            
            # Platform-specific optimizations
            optimized_content = {
                "platform": platform_key,
                "original_content": content,
                "optimizations": {}
            }
            
            # Title/Caption optimization
            optimized_caption = await self._optimize_caption_for_platform(
                original_title, original_description, platform_key, optimization_strategy
            )
            optimized_content["optimizations"]["caption"] = optimized_caption
            
            # Hashtag optimization
            optimized_hashtags = await self._optimize_hashtags_for_platform(
                original_tags, platform_key, optimization_strategy
            )
            optimized_content["optimizations"]["hashtags"] = optimized_hashtags
            
            # Timing optimization
            optimal_timing = self._get_optimal_posting_time(platform_key)
            optimized_content["optimizations"]["posting_schedule"] = optimal_timing
            
            # Content format suggestions
            format_suggestions = await self._get_format_suggestions(platform_key, content)
            optimized_content["optimizations"]["format_suggestions"] = format_suggestions
            
            # Engagement boosters
            engagement_tactics = await self._get_engagement_tactics(platform_key, optimization_strategy)
            optimized_content["optimizations"]["engagement_tactics"] = engagement_tactics
            
            # Performance predictions
            performance_prediction = self._predict_platform_performance(
                optimized_content, platform_key, optimization_strategy
            )
            optimized_content["performance_prediction"] = performance_prediction
            
            return optimized_content
            
        except Exception as e:
            return {"error": f"Platform optimization error: {str(e)}"}
    
    async def _optimize_caption_for_platform(
        self, 
        title: str, 
        description: str, 
        platform: str, 
        strategy: OptimizationStrategy
    ) -> Dict[str, Any]:
        """Generate platform-optimized captions"""
        
        platform_guidelines = {
            "instagram_reels": {
                "max_length": 2200,
                "hook_style": "question_or_statement",
                "cta_placement": "end",
                "emoji_usage": "moderate"
            },
            "instagram_post": {
                "max_length": 2200,
                "hook_style": "storytelling",
                "cta_placement": "middle_and_end",
                "emoji_usage": "high"
            },
            "instagram_story": {
                "max_length": 500,
                "hook_style": "direct_question",
                "cta_placement": "immediate",
                "emoji_usage": "high"
            },
            "tiktok": {
                "max_length": 300,
                "hook_style": "trending_phrase",
                "cta_placement": "integrated",
                "emoji_usage": "minimal"
            },
            "youtube_shorts": {
                "max_length": 1000,
                "hook_style": "value_proposition",
                "cta_placement": "end",
                "emoji_usage": "low"
            }
        }
        
        guidelines = platform_guidelines.get(platform, platform_guidelines["instagram_reels"])
        
        # Generate platform-specific caption
        caption_prompt = f"""
        Optimize this content for {platform}:
        Original Title: {title}
        Original Description: {description[:500]}
        
        Platform Guidelines:
        - Max length: {guidelines['max_length']} characters
        - Hook style: {guidelines['hook_style']}
        - CTA placement: {guidelines['cta_placement']}
        - Emoji usage: {guidelines['emoji_usage']}
        - Strategy: {strategy.value}
        
        Generate an engaging, platform-optimized caption that drives {strategy.value}.
        """
        
        optimized_caption = await sarvam_service.generate_multilingual_titles(
            caption_prompt, languages=["english"], count=1
        )
        
        return {
            "optimized_caption": optimized_caption.get("content", ""),
            "platform_guidelines": guidelines,
            "character_count": len(optimized_caption.get("content", "")),
            "optimization_score": self._calculate_caption_score(optimized_caption.get("content", ""), platform)
        }
    
    async def _optimize_hashtags_for_platform(
        self, 
        original_tags: List[str], 
        platform: str, 
        strategy: OptimizationStrategy
    ) -> Dict[str, Any]:
        """Generate platform-optimized hashtags"""
        
        platform_specs = self.platform_specs[platform]
        max_hashtags = platform_specs["max_hashtags"]
        optimal_hashtags = platform_specs["optimal_hashtags"]
        
        # Hashtag categories
        hashtag_categories = {
            "trending": [],  # High volume, high competition
            "niche": [],     # Medium volume, medium competition
            "branded": [],   # Low volume, low competition
            "community": []  # Engagement-focused
        }
        
        # Generate trending hashtags for platform
        trending_hashtags = await self._get_trending_hashtags(platform, strategy)
        hashtag_categories["trending"] = trending_hashtags[:2]
        
        # Generate niche hashtags from original tags
        niche_hashtags = await self._generate_niche_hashtags(original_tags, platform)
        hashtag_categories["niche"] = niche_hashtags[:3]
        
        # Generate community hashtags
        community_hashtags = await self._generate_community_hashtags(platform, strategy)
        hashtag_categories["community"] = community_hashtags[:2]
        
        # Combine optimized hashtag mix
        optimized_hashtags = []
        for category, tags in hashtag_categories.items():
            optimized_hashtags.extend(tags)
        
        # Limit to optimal count
        final_hashtags = optimized_hashtags[:optimal_hashtags]
        
        return {
            "optimized_hashtags": final_hashtags,
            "hashtag_categories": hashtag_categories,
            "total_hashtags": len(final_hashtags),
            "platform_limits": {
                "max_allowed": max_hashtags,
                "recommended": optimal_hashtags
            },
            "hashtag_strategy": f"Optimized for {strategy.value} on {platform}"
        }
    
    async def _get_trending_hashtags(self, platform: str, strategy: OptimizationStrategy) -> List[str]:
        """Get current trending hashtags for platform"""
        
        # Platform-specific trending hashtags (would integrate with real APIs)
        trending_by_platform = {
            "instagram_reels": [
                "#reels", "#trending", "#viral", "#explore", "#music", "#dance", "#comedy", "#lifestyle"
            ],
            "instagram_post": [
                "#instagram", "#photography", "#art", "#lifestyle", "#fashion", "#travel", "#food", "#fitness"
            ],
            "instagram_story": [
                "#story", "#behindthescenes", "#daily", "#mood", "#vibes", "#question", "#poll", "#life"
            ],
            "tiktok": [
                "#fyp", "#foryou", "#viral", "#trending", "#tiktok", "#music", "#comedy", "#challenge"
            ],
            "youtube_shorts": [
                "#shorts", "#youtube", "#viral", "#trending", "#music", "#tutorial", "#tips", "#facts"
            ]
        }
        
        base_hashtags = trending_by_platform.get(platform, [])
        
        # Strategy-specific additions
        strategy_hashtags = {
            "viral_focused": ["#viral", "#trending", "#fyp", "#explore"],
            "engagement_focused": ["#community", "#interactive", "#engagement", "#connect"],
            "educational_focused": ["#learn", "#tips", "#tutorial", "#howto", "#education"],
            "brand_awareness": ["#brand", "#business", "#professional", "#quality"]
        }
        
        strategy_specific = strategy_hashtags.get(strategy.value, [])
        
        return base_hashtags[:4] + strategy_specific[:2]
    
    async def _generate_niche_hashtags(self, original_tags: List[str], platform: str) -> List[str]:
        """Generate niche-specific hashtags from original content"""
        
        niche_hashtags = []
        for tag in original_tags[:5]:  # Use first 5 original tags
            # Convert to platform-appropriate format
            if tag.startswith("#"):
                niche_hashtags.append(tag.lower())
            else:
                niche_hashtags.append(f"#{tag.lower().replace(' ', '')}")
        
        # Add platform-specific variations
        platform_variants = {
            "instagram_reels": ["reels", "ig", "insta"],
            "tiktok": ["tiktok", "tt"],
            "youtube_shorts": ["shorts", "yt", "youtube"]
        }
        
        variants = platform_variants.get(platform, [])
        for variant in variants[:1]:
            if niche_hashtags and variant:
                base_tag = niche_hashtags[0].replace("#", "")
                niche_hashtags.append(f"#{base_tag}{variant}")
        
        return niche_hashtags[:5]
    
    async def _generate_community_hashtags(self, platform: str, strategy: OptimizationStrategy) -> List[str]:
        """Generate community-focused hashtags"""
        
        community_hashtags = {
            "instagram_reels": ["#reelscommunity", "#creators", "#contentcreator"],
            "instagram_post": ["#instacommunity", "#photooftheday", "#instadaily"],
            "tiktok": ["#tiktokcommunity", "#creators", "#foryoupage"],
            "youtube_shorts": ["#youtubecommunity", "#shortscreator", "#youtuber"]
        }
        
        return community_hashtags.get(platform, ["#community", "#creators"])[:3]
    
    def _get_optimal_posting_time(self, platform: str) -> Dict[str, Any]:
        """Get optimal posting times for platform"""
        
        platform_specs = self.platform_specs[platform]
        peak_times = platform_specs["peak_posting_times"]
        
        # Get timezone-adjusted recommendations
        now = datetime.now()
        today_recommendations = []
        
        for time_str in peak_times:
            hour, minute = map(int, time_str.split(":"))
            posting_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            if posting_time > now:
                today_recommendations.append(posting_time.strftime("%H:%M"))
            else:
                tomorrow_time = posting_time + timedelta(days=1)
                today_recommendations.append(tomorrow_time.strftime("%H:%M (tomorrow)"))
        
        return {
            "platform": platform,
            "peak_times": peak_times,
            "next_optimal_times": today_recommendations[:2],
            "timezone": "Local",
            "recommendation": f"Post within next 2 hours: {today_recommendations[0] if today_recommendations else 'Check tomorrow'}"
        }
    
    async def _get_format_suggestions(self, platform: str, content: Dict[str, Any]) -> Dict[str, Any]:
        """Get format optimization suggestions for platform"""
        
        platform_specs = self.platform_specs[platform]
        
        format_suggestions = {
            "aspect_ratio": platform_specs["aspect_ratio"],
            "duration": {
                "max": platform_specs["max_duration"],
                "optimal": platform_specs["optimal_duration"],
                "recommendation": f"Keep video under {platform_specs['optimal_duration']} seconds for best performance"
            },
            "content_hooks": platform_specs["content_hooks"],
            "visual_elements": []
        }
        
        # Platform-specific visual recommendations
        if platform == "instagram_reels":
            format_suggestions["visual_elements"] = [
                "Quick cuts every 2-3 seconds",
                "Text overlays with trending fonts", 
                "Trending audio/music",
                "Strong opening hook in first 3 seconds"
            ]
        elif platform == "tiktok":
            format_suggestions["visual_elements"] = [
                "Jump cuts and transitions",
                "Trending effects and filters",
                "Text-to-speech or voiceover",
                "Vertical format optimization"
            ]
        elif platform == "youtube_shorts":
            format_suggestions["visual_elements"] = [
                "Clear value proposition upfront",
                "Subscribe reminder at end",
                "Thumbnail-style text overlay",
                "Call-to-action for main channel"
            ]
        
        return format_suggestions
    
    async def _get_engagement_tactics(self, platform: str, strategy: OptimizationStrategy) -> List[Dict[str, str]]:
        """Get engagement-boosting tactics for platform"""
        
        base_tactics = {
            "instagram_reels": [
                {"tactic": "Ask question in caption", "impact": "high", "timing": "immediate"},
                {"tactic": "Use trending audio", "impact": "high", "timing": "creation"},
                {"tactic": "Add story polls after posting", "impact": "medium", "timing": "post_publish"},
                {"tactic": "Respond to comments quickly", "impact": "high", "timing": "first_hour"}
            ],
            "tiktok": [
                {"tactic": "Use trending hashtags", "impact": "high", "timing": "creation"},
                {"tactic": "Engage with trending challenges", "impact": "high", "timing": "creation"},
                {"tactic": "Reply to comments with videos", "impact": "medium", "timing": "ongoing"},
                {"tactic": "Post consistently at peak times", "impact": "high", "timing": "scheduling"}
            ],
            "youtube_shorts": [
                {"tactic": "Strong thumbnail-style opening", "impact": "high", "timing": "creation"},
                {"tactic": "Clear call-to-action", "impact": "medium", "timing": "creation"},
                {"tactic": "Pin engaging comment", "impact": "medium", "timing": "post_publish"},
                {"tactic": "Cross-promote on main channel", "impact": "high", "timing": "post_publish"}
            ]
        }
        
        platform_tactics = base_tactics.get(platform, [])
        
        # Strategy-specific additions
        if strategy == OptimizationStrategy.VIRAL_FOCUSED:
            platform_tactics.append({
                "tactic": "Create controversy or strong opinion", 
                "impact": "high", 
                "timing": "creation"
            })
        elif strategy == OptimizationStrategy.EDUCATIONAL_FOCUSED:
            platform_tactics.append({
                "tactic": "Add 'Save this post' CTA", 
                "impact": "medium", 
                "timing": "creation"
            })
        
        return platform_tactics[:5]
    
    def _predict_platform_performance(
        self, 
        optimized_content: Dict[str, Any], 
        platform: str, 
        strategy: OptimizationStrategy
    ) -> Dict[str, Any]:
        """Predict performance metrics for optimized content"""
        
        # Base performance metrics (would use ML models in production)
        base_metrics = {
            "instagram_reels": {"views": (1000, 50000), "engagement_rate": (2.5, 8.0)},
            "instagram_post": {"views": (500, 10000), "engagement_rate": (1.5, 6.0)},
            "tiktok": {"views": (5000, 500000), "engagement_rate": (3.0, 15.0)},
            "youtube_shorts": {"views": (1000, 100000), "engagement_rate": (2.0, 10.0)}
        }
        
        platform_base = base_metrics.get(platform, {"views": (1000, 10000), "engagement_rate": (2.0, 5.0)})
        
        # Calculate optimization multiplier
        optimization_score = self._calculate_optimization_score(optimized_content, platform)
        multiplier = 1 + (optimization_score / 100)
        
        predicted_views_min = int(platform_base["views"][0] * multiplier)
        predicted_views_max = int(platform_base["views"][1] * multiplier)
        
        predicted_engagement_min = round(platform_base["engagement_rate"][0] * multiplier, 2)
        predicted_engagement_max = round(platform_base["engagement_rate"][1] * multiplier, 2)
        
        return {
            "platform": platform,
            "optimization_score": optimization_score,
            "predicted_views_range": f"{predicted_views_min:,} - {predicted_views_max:,}",
            "predicted_engagement_rate": f"{predicted_engagement_min}% - {predicted_engagement_max}%",
            "confidence_level": "Medium",
            "key_success_factors": self.platform_specs[platform]["algorithm_factors"],
            "risk_factors": [
                "Algorithm changes",
                "Content saturation",
                "Timing competition",
                "Trending shifts"
            ]
        }
    
    def _calculate_optimization_score(self, optimized_content: Dict[str, Any], platform: str) -> int:
        """Calculate optimization score for content"""
        
        score = 0
        optimizations = optimized_content.get("optimizations", {})
        
        # Caption score
        if "caption" in optimizations:
            caption_score = optimizations["caption"].get("optimization_score", 0)
            score += caption_score * 0.3
        
        # Hashtag score
        if "hashtags" in optimizations:
            hashtag_count = len(optimizations["hashtags"].get("optimized_hashtags", []))
            optimal_count = self.platform_specs[platform]["optimal_hashtags"]
            hashtag_score = min(hashtag_count / optimal_count, 1.0) * 25
            score += hashtag_score
        
        # Timing score
        if "posting_schedule" in optimizations:
            score += 20  # Always add points for optimal timing
        
        # Format score
        if "format_suggestions" in optimizations:
            score += 15  # Points for following format guidelines
        
        # Engagement tactics score
        if "engagement_tactics" in optimizations:
            tactics_count = len(optimizations["engagement_tactics"])
            score += min(tactics_count * 2, 10)
        
        return min(int(score), 100)
    
    def _calculate_caption_score(self, caption: str, platform: str) -> int:
        """Calculate caption optimization score"""
        
        platform_specs = self.platform_specs[platform]
        score = 0
        
        # Length check
        if len(caption) > 0:
            score += 20
        
        # Engagement elements
        if "?" in caption:  # Questions
            score += 15
        if any(emoji in caption for emoji in ["💯", "🔥", "❤️", "👍", "✨"]):  # Popular emojis
            score += 10
        if "#" in caption:  # Hashtags
            score += 15
        if any(word in caption.lower() for word in ["comment", "share", "save", "follow"]):  # CTAs
            score += 20
        
        # Platform-specific bonuses
        if platform == "tiktok" and len(caption) <= 150:  # Short and punchy
            score += 10
        if platform in ["instagram_reels", "instagram_post"] and len(caption) >= 100:  # Detailed
            score += 10
        
        return min(score, 100)
    
    async def create_distribution_plan(
        self, 
        content: Dict[str, Any], 
        target_platforms: List[PlatformType],
        priority_strategy: OptimizationStrategy = OptimizationStrategy.ENGAGEMENT_FOCUSED
    ) -> Dict[str, Any]:
        """Create comprehensive cross-platform distribution plan"""
        
        try:
            distribution_plan = {
                "original_content": content,
                "target_platforms": [p.value for p in target_platforms],
                "distribution_strategy": priority_strategy.value,
                "platform_optimizations": {},
                "posting_schedule": {},
                "performance_predictions": {},
                "cross_platform_tactics": []
            }
            
            # Optimize for each platform
            for platform in target_platforms:
                optimization = await self.optimize_content_for_platform(
                    content, platform, priority_strategy
                )
                distribution_plan["platform_optimizations"][platform.value] = optimization
                
                # Extract posting schedule
                if "posting_schedule" in optimization.get("optimizations", {}):
                    distribution_plan["posting_schedule"][platform.value] = optimization["optimizations"]["posting_schedule"]
                
                # Extract performance predictions
                if "performance_prediction" in optimization:
                    distribution_plan["performance_predictions"][platform.value] = optimization["performance_prediction"]
            
            # Cross-platform tactics
            distribution_plan["cross_platform_tactics"] = [
                "Stagger posting times across platforms (30min intervals)",
                "Cross-promote content between platforms",
                "Use platform-specific CTAs to drive traffic",
                "Monitor performance and adjust strategy",
                "Repurpose top-performing content variations"
            ]
            
            # Overall success metrics
            distribution_plan["success_metrics"] = {
                "total_predicted_reach": self._calculate_total_reach(distribution_plan),
                "cross_platform_engagement": "Monitor unified engagement across all platforms",
                "conversion_tracking": "Track profile visits and follow-through actions"
            }
            
            return distribution_plan
            
        except Exception as e:
            return {"error": f"Distribution plan error: {str(e)}"}
    
    def _calculate_total_reach(self, distribution_plan: Dict[str, Any]) -> str:
        """Calculate estimated total reach across all platforms"""
        
        total_min = 0
        total_max = 0
        
        for platform, prediction in distribution_plan["performance_predictions"].items():
            if "predicted_views_range" in prediction:
                views_range = prediction["predicted_views_range"]
                # Parse range like "1,000 - 50,000"
                views_parts = views_range.replace(",", "").split(" - ")
                if len(views_parts) == 2:
                    total_min += int(views_parts[0])
                    total_max += int(views_parts[1])
        
        return f"{total_min:,} - {total_max:,} total views across all platforms"
    
    async def get_platform_trends(self, platform: PlatformType, category: str = "general") -> Dict[str, Any]:
        """Get current trends and insights for specific platform"""
        
        try:
            platform_key = platform.value
            
            # Mock trend data (would integrate with real APIs)
            trends_data = {
                "platform": platform_key,
                "category": category,
                "trending_topics": await self._get_trending_topics(platform_key, category),
                "trending_hashtags": await self._get_trending_hashtags(platform_key, OptimizationStrategy.VIRAL_FOCUSED),
                "content_formats": self._get_trending_formats(platform_key),
                "optimal_posting_times": self._get_optimal_posting_time(platform_key),
                "algorithm_insights": self._get_algorithm_insights(platform_key),
                "competitor_analysis": await self._get_competitor_insights(platform_key, category)
            }
            
            return trends_data
            
        except Exception as e:
            return {"error": f"Trends analysis error: {str(e)}"}
    
    async def _get_trending_topics(self, platform: str, category: str) -> List[Dict[str, Any]]:
        """Get trending topics for platform and category"""
        
        # Mock trending topics (would use real APIs)
        trending_topics = [
            {"topic": "AI & Technology", "engagement": "high", "competition": "medium"},
            {"topic": "Lifestyle Tips", "engagement": "high", "competition": "high"},
            {"topic": "Behind the Scenes", "engagement": "medium", "competition": "low"},
            {"topic": "Educational Content", "engagement": "medium", "competition": "medium"},
            {"topic": "Music & Audio", "engagement": "high", "competition": "high"}
        ]
        
        return trending_topics[:5]
    
    def _get_trending_formats(self, platform: str) -> List[Dict[str, str]]:
        """Get trending content formats for platform"""
        
        format_trends = {
            "instagram_reels": [
                {"format": "Quick tutorials", "performance": "high"},
                {"format": "Before/After reveals", "performance": "high"},
                {"format": "Trending audio compilations", "performance": "medium"},
                {"format": "Day-in-the-life content", "performance": "medium"}
            ],
            "tiktok": [
                {"format": "POV videos", "performance": "high"},
                {"format": "Trend recreations", "performance": "high"},
                {"format": "Educational content", "performance": "medium"},
                {"format": "Comedy skits", "performance": "high"}
            ],
            "youtube_shorts": [
                {"format": "Quick tips/hacks", "performance": "high"},
                {"format": "Reaction content", "performance": "medium"},
                {"format": "Mini tutorials", "performance": "high"},
                {"format": "Facts & statistics", "performance": "medium"}
            ]
        }
        
        return format_trends.get(platform, [])
    
    def _get_algorithm_insights(self, platform: str) -> Dict[str, Any]:
        """Get current algorithm insights for platform"""
        
        algorithm_insights = {
            "instagram_reels": {
                "priority_factors": ["completion_rate", "shares", "saves", "comments"],
                "recent_changes": "Increased focus on original content",
                "optimization_tips": [
                    "Post during peak hours",
                    "Use trending audio",
                    "Encourage saves and shares",
                    "Respond to comments quickly"
                ]
            },
            "tiktok": {
                "priority_factors": ["watch_time", "completion_rate", "shares", "user_interactions"],
                "recent_changes": "Emphasis on longer-form content",
                "optimization_tips": [
                    "Hook viewers in first 3 seconds",
                    "Use trending sounds and effects",
                    "Encourage duets and responses",
                    "Post consistently"
                ]
            },
            "youtube_shorts": {
                "priority_factors": ["watch_time", "likes", "comments", "subscribers_gained"],
                "recent_changes": "Better integration with long-form content",
                "optimization_tips": [
                    "Clear value proposition",
                    "Strong call-to-action",
                    "Link to main channel content",
                    "Use YouTube-specific hashtags"
                ]
            }
        }
        
        return algorithm_insights.get(platform, {})
    
    async def _get_competitor_insights(self, platform: str, category: str) -> Dict[str, Any]:
        """Get competitor insights for platform and category"""
        
        # Mock competitor data (would analyze real competitors)
        return {
            "top_performers": [
                {"account": "competitor_1", "avg_views": "50K", "engagement_rate": "8.5%"},
                {"account": "competitor_2", "avg_views": "35K", "engagement_rate": "6.2%"},
                {"account": "competitor_3", "avg_views": "28K", "engagement_rate": "7.1%"}
            ],
            "content_strategies": [
                "Educational content performs 40% better",
                "User-generated content drives 60% more engagement",
                "Cross-platform promotion increases reach by 25%"
            ],
            "posting_patterns": {
                "frequency": "Daily posting shows 30% better performance",
                "timing": "Consistent posting times build stronger audience",
                "format_mix": "60% video, 30% carousel, 10% static images"
            }
        }

# Create service instance
cross_platform_optimizer = CrossPlatformOptimizer()