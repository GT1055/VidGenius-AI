"""
VidGenius AI - Video Performance & Playlist Optimization Engine
Advanced optimization based on real-time performance data
"""

import asyncio
from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime, timedelta
import json
import math
from dataclasses import dataclass
from app.core.config import settings
from app.services.youtube_api import youtube_service

@dataclass
class OptimizationSuggestion:
    type: str
    priority: str  # "critical", "high", "medium", "low"
    title: str
    description: str
    expected_impact: str
    implementation_effort: str
    timeline: str
    confidence_score: float

@dataclass
class PerformanceMetrics:
    views: int
    likes: int
    comments: int
    shares: int
    watch_time_minutes: float
    ctr: float
    retention_rate: float
    engagement_rate: float

class VideoPerformanceOptimizer:
    """Advanced video performance optimization engine"""
    
    def __init__(self):
        self.optimization_weights = {
            "title": 0.25,
            "thumbnail": 0.30,
            "description": 0.15,
            "tags": 0.10,
            "timing": 0.10,
            "engagement": 0.10
        }
    
    async def analyze_video_performance(self, video_id: str) -> Dict[str, Any]:
        """Comprehensive video performance analysis"""
        
        # Get video data from YouTube API
        video_analytics = await youtube_service.get_video_analytics(video_id)
        
        if "error" in video_analytics:
            return video_analytics
        
        # Extract performance metrics
        performance = self.extract_performance_metrics(video_analytics)
        
        # Analyze optimization opportunities
        optimization_opportunities = await self.identify_optimization_opportunities(
            video_analytics, performance
        )
        
        # Generate predictive insights
        predictive_insights = await self.generate_predictive_insights(
            video_analytics, performance
        )
        
        # Calculate overall performance score
        performance_score = self.calculate_performance_score(performance, video_analytics)
        
        return {
            "video_id": video_id,
            "performance_score": performance_score,
            "current_metrics": performance,
            "optimization_opportunities": optimization_opportunities,
            "predictive_insights": predictive_insights,
            "competitive_analysis": await self.analyze_competition(video_analytics),
            "playlist_suggestions": await self.generate_playlist_suggestions(video_analytics)
        }
    
    def extract_performance_metrics(self, video_analytics: Dict[str, Any]) -> PerformanceMetrics:
        """Extract key performance metrics from video data"""
        
        stats = video_analytics.get("performance", {})
        
        views = stats.get("viewCount", 0)
        likes = stats.get("likeCount", 0)
        comments = stats.get("commentCount", 0)
        
        # Calculate derived metrics
        engagement_rate = ((likes + comments) / max(views, 1)) * 100 if views > 0 else 0
        
        # Simulate additional metrics (in real implementation, get from YouTube Analytics API)
        estimated_ctr = min((likes / max(views, 1)) * 50, 10.0)  # Simulated CTR
        estimated_retention = max(30, 100 - (views / 1000))  # Simulated retention
        estimated_watch_time = (views * estimated_retention / 100) * 3  # Estimated watch time
        
        return PerformanceMetrics(
            views=views,
            likes=likes,
            comments=comments,
            shares=int(views * 0.02),  # Simulated
            watch_time_minutes=estimated_watch_time,
            ctr=estimated_ctr,
            retention_rate=estimated_retention,
            engagement_rate=engagement_rate
        )
    
    async def identify_optimization_opportunities(
        self, 
        video_analytics: Dict[str, Any], 
        performance: PerformanceMetrics
    ) -> List[OptimizationSuggestion]:
        """Identify specific optimization opportunities"""
        
        suggestions = []
        basic_info = video_analytics.get("basic_info", {})
        seo_analysis = video_analytics.get("seo_analysis", {})
        
        # Title Optimization
        title_analysis = seo_analysis.get("title_analysis", {})
        if not title_analysis.get("optimal_length", False):
            suggestions.append(OptimizationSuggestion(
                type="title",
                priority="high",
                title="Optimize Title Length",
                description="Your title should be 50-60 characters for optimal SEO performance",
                expected_impact="15-25% improvement in CTR",
                implementation_effort="Low",
                timeline="Immediate",
                confidence_score=0.85
            ))
        
        # Engagement Optimization
        if performance.engagement_rate < 2.0:
            suggestions.append(OptimizationSuggestion(
                type="engagement",
                priority="critical",
                title="Improve Engagement Strategy",
                description="Low engagement rate detected. Add stronger call-to-actions and interactive elements",
                expected_impact="30-50% improvement in engagement",
                implementation_effort="Medium",
                timeline="1-2 days",
                confidence_score=0.92
            ))
        
        # Thumbnail Optimization
        if performance.ctr < 3.0:
            suggestions.append(OptimizationSuggestion(
                type="thumbnail",
                priority="high",
                title="A/B Test Thumbnail Variants",
                description="Low CTR indicates thumbnail optimization opportunity",
                expected_impact="20-35% improvement in CTR",
                implementation_effort="Medium",
                timeline="24-48 hours",
                confidence_score=0.78
            ))
        
        # Description Optimization
        desc_analysis = seo_analysis.get("description_analysis", {})
        if not desc_analysis.get("optimal_length", False):
            suggestions.append(OptimizationSuggestion(
                type="description",
                priority="medium",
                title="Expand Video Description",
                description="Add detailed description with keywords and timestamps",
                expected_impact="10-15% improvement in searchability",
                implementation_effort="Low",
                timeline="30 minutes",
                confidence_score=0.70
            ))
        
        # Tags Optimization
        tags_analysis = seo_analysis.get("tags_analysis", {})
        if not tags_analysis.get("optimal_count", False):
            suggestions.append(OptimizationSuggestion(
                type="tags",
                priority="medium",
                title="Optimize Video Tags",
                description="Add relevant tags to improve discoverability",
                expected_impact="8-12% improvement in search ranking",
                implementation_effort="Low",
                timeline="15 minutes",
                confidence_score=0.65
            ))
        
        # Performance-based suggestions
        if performance.retention_rate < 40:
            suggestions.append(OptimizationSuggestion(
                type="content",
                priority="critical",
                title="Improve Content Retention",
                description="Low retention rate suggests content pacing issues",
                expected_impact="25-40% improvement in watch time",
                implementation_effort="High",
                timeline="Next video",
                confidence_score=0.88
            ))
        
        # Sort by priority and confidence
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        suggestions.sort(key=lambda x: (priority_order[x.priority], -x.confidence_score))
        
        return suggestions
    
    async def generate_predictive_insights(
        self, 
        video_analytics: Dict[str, Any], 
        performance: PerformanceMetrics
    ) -> Dict[str, Any]:
        """Generate predictive insights for video performance"""
        
        # Simulate predictive model (in real implementation, use ML models)
        current_trajectory = self.calculate_growth_trajectory(performance)
        
        # Predict 24h, 7d, 30d performance
        predictions = {
            "24_hour_forecast": {
                "views": int(performance.views * current_trajectory * 1.2),
                "engagement": performance.engagement_rate * 1.1,
                "confidence": 0.75
            },
            "7_day_forecast": {
                "views": int(performance.views * current_trajectory * 2.5),
                "engagement": performance.engagement_rate * 1.3,
                "confidence": 0.65
            },
            "30_day_forecast": {
                "views": int(performance.views * current_trajectory * 5.0),
                "engagement": performance.engagement_rate * 1.5,
                "confidence": 0.45
            }
        }
        
        # Performance ceiling analysis
        performance_ceiling = self.estimate_performance_ceiling(video_analytics, performance)
        
        # Viral potential analysis
        viral_score = self.calculate_viral_potential(performance)
        
        return {
            "predictions": predictions,
            "growth_trajectory": current_trajectory,
            "performance_ceiling": performance_ceiling,
            "viral_potential": {
                "score": viral_score,
                "likelihood": "high" if viral_score > 0.7 else "medium" if viral_score > 0.4 else "low",
                "factors": self.identify_viral_factors(performance)
            },
            "optimization_impact": {
                "potential_views_lift": f"{int(performance_ceiling - performance.views):,}",
                "confidence": 0.68
            }
        }
    
    def calculate_growth_trajectory(self, performance: PerformanceMetrics) -> float:
        """Calculate current growth trajectory"""
        
        # Simplified trajectory calculation based on engagement metrics
        base_growth = 1.0
        
        if performance.engagement_rate > 3.0:
            base_growth *= 1.5
        elif performance.engagement_rate > 1.5:
            base_growth *= 1.2
        
        if performance.ctr > 5.0:
            base_growth *= 1.3
        elif performance.ctr > 3.0:
            base_growth *= 1.1
        
        if performance.retention_rate > 60:
            base_growth *= 1.4
        elif performance.retention_rate > 40:
            base_growth *= 1.2
        
        return min(base_growth, 3.0)  # Cap at 3x growth
    
    def estimate_performance_ceiling(
        self, 
        video_analytics: Dict[str, Any], 
        performance: PerformanceMetrics
    ) -> int:
        """Estimate maximum potential performance"""
        
        # Base ceiling on current performance
        base_ceiling = performance.views * 3
        
        # Adjust based on optimization opportunities
        seo_analysis = video_analytics.get("seo_analysis", {})
        
        multipliers = []
        
        # Title optimization potential
        if not seo_analysis.get("title_analysis", {}).get("optimal_length", False):
            multipliers.append(1.25)
        
        # Description optimization potential
        if not seo_analysis.get("description_analysis", {}).get("optimal_length", False):
            multipliers.append(1.15)
        
        # Thumbnail optimization potential (based on low CTR)
        if performance.ctr < 3.0:
            multipliers.append(1.35)
        
        # Engagement optimization potential
        if performance.engagement_rate < 2.0:
            multipliers.append(1.50)
        
        # Apply multipliers
        for multiplier in multipliers:
            base_ceiling *= multiplier
        
        return int(base_ceiling)
    
    def calculate_viral_potential(self, performance: PerformanceMetrics) -> float:
        """Calculate viral potential score (0-1)"""
        
        factors = []
        
        # Engagement rate factor
        engagement_factor = min(performance.engagement_rate / 5.0, 1.0)
        factors.append(engagement_factor * 0.4)
        
        # CTR factor
        ctr_factor = min(performance.ctr / 10.0, 1.0)
        factors.append(ctr_factor * 0.3)
        
        # Retention factor
        retention_factor = min(performance.retention_rate / 80.0, 1.0)
        factors.append(retention_factor * 0.3)
        
        return sum(factors)
    
    def identify_viral_factors(self, performance: PerformanceMetrics) -> List[str]:
        """Identify factors contributing to viral potential"""
        
        factors = []
        
        if performance.engagement_rate > 3.0:
            factors.append("High engagement rate")
        
        if performance.ctr > 5.0:
            factors.append("Excellent click-through rate")
        
        if performance.retention_rate > 60:
            factors.append("Strong viewer retention")
        
        if performance.shares > performance.views * 0.05:
            factors.append("High share rate")
        
        if performance.comments > performance.views * 0.02:
            factors.append("Active comment engagement")
        
        return factors if factors else ["Standard performance metrics"]
    
    def calculate_performance_score(
        self, 
        performance: PerformanceMetrics, 
        video_analytics: Dict[str, Any]
    ) -> int:
        """Calculate overall performance score (0-100)"""
        
        scores = {}
        
        # Engagement score (30%)
        engagement_score = min(performance.engagement_rate * 10, 30)
        scores["engagement"] = engagement_score
        
        # CTR score (25%)
        ctr_score = min(performance.ctr * 2.5, 25)
        scores["ctr"] = ctr_score
        
        # Retention score (25%)
        retention_score = min(performance.retention_rate / 4, 25)
        scores["retention"] = retention_score
        
        # SEO score (20%)
        seo_analysis = video_analytics.get("seo_analysis", {})
        seo_factors = 0
        
        if seo_analysis.get("title_analysis", {}).get("optimal_length", False):
            seo_factors += 5
        if seo_analysis.get("description_analysis", {}).get("optimal_length", False):
            seo_factors += 5
        if seo_analysis.get("tags_analysis", {}).get("optimal_count", False):
            seo_factors += 5
        if len(seo_analysis.get("tags_analysis", {}).get("tags", [])) > 0:
            seo_factors += 5
        
        scores["seo"] = seo_factors
        
        total_score = sum(scores.values())
        return min(int(total_score), 100)
    
    async def analyze_competition(self, video_analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze competitive landscape for similar videos"""
        
        basic_info = video_analytics.get("basic_info", {})
        title = basic_info.get("title", "")
        tags = basic_info.get("tags", [])
        
        # Search for similar videos
        search_query = " ".join(title.split()[:3])  # Use first 3 words of title
        similar_videos = await youtube_service.search_videos(search_query, max_results=20)
        
        if "error" in similar_videos:
            return {"error": "Could not analyze competition"}
        
        competitor_videos = similar_videos.get("videos", [])
        
        # Analyze competitor performance
        competitor_stats = {
            "average_views": 0,
            "average_likes": 0,
            "average_comments": 0,
            "top_performer": None,
            "performance_gaps": []
        }
        
        if competitor_videos:
            total_views = sum(v["statistics"]["viewCount"] for v in competitor_videos)
            total_likes = sum(v["statistics"]["likeCount"] for v in competitor_videos)
            total_comments = sum(v["statistics"]["commentCount"] for v in competitor_videos)
            
            competitor_stats["average_views"] = total_views // len(competitor_videos)
            competitor_stats["average_likes"] = total_likes // len(competitor_videos)
            competitor_stats["average_comments"] = total_comments // len(competitor_videos)
            
            # Find top performer
            top_video = max(competitor_videos, key=lambda x: x["statistics"]["viewCount"])
            competitor_stats["top_performer"] = {
                "title": top_video["title"],
                "views": top_video["statistics"]["viewCount"],
                "channel": top_video["channelTitle"]
            }
            
            # Identify performance gaps
            current_views = video_analytics.get("performance", {}).get("viewCount", 0)
            if competitor_stats["average_views"] > current_views:
                gap = competitor_stats["average_views"] - current_views
                competitor_stats["performance_gaps"].append({
                    "metric": "views",
                    "gap": gap,
                    "improvement_potential": f"{(gap/current_views)*100:.1f}%" if current_views > 0 else "N/A"
                })
        
        return competitor_stats


class PlaylistOptimizer:
    """Advanced playlist optimization engine"""
    
    def __init__(self):
        self.performance_optimizer = VideoPerformanceOptimizer()
    
    async def analyze_playlist_performance(self, playlist_id: str) -> Dict[str, Any]:
        """Analyze playlist performance and optimization opportunities"""
        
        # Get playlist videos (simulated - would use YouTube API)
        playlist_videos = await self.get_playlist_videos(playlist_id)
        
        # Analyze individual video performance
        video_performances = []
        for video in playlist_videos:
            performance = await self.performance_optimizer.analyze_video_performance(video["id"])
            video_performances.append(performance)
        
        # Playlist-level analysis
        playlist_insights = self.analyze_playlist_structure(playlist_videos, video_performances)
        
        # Generate optimization recommendations
        optimization_recommendations = self.generate_playlist_optimizations(
            playlist_videos, video_performances, playlist_insights
        )
        
        return {
            "playlist_id": playlist_id,
            "video_count": len(playlist_videos),
            "playlist_insights": playlist_insights,
            "optimization_recommendations": optimization_recommendations,
            "performance_summary": self.calculate_playlist_performance_summary(video_performances)
        }
    
    async def get_playlist_videos(self, playlist_id: str) -> List[Dict[str, Any]]:
        """Get videos from playlist (simulated)"""
        
        # In real implementation, use YouTube API to fetch playlist videos
        # For now, return sample data
        return [
            {"id": "video1", "title": "Sample Video 1", "position": 1},
            {"id": "video2", "title": "Sample Video 2", "position": 2},
            {"id": "video3", "title": "Sample Video 3", "position": 3}
        ]
    
    def analyze_playlist_structure(
        self, 
        videos: List[Dict[str, Any]], 
        performances: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze playlist structure and flow"""
        
        # Analyze video ordering effectiveness
        view_progression = []
        engagement_progression = []
        
        for performance in performances:
            if "current_metrics" in performance:
                metrics = performance["current_metrics"]
                view_progression.append(metrics.views)
                engagement_progression.append(metrics.engagement_rate)
        
        # Calculate drop-off rates
        dropoff_rates = []
        for i in range(len(view_progression) - 1):
            if view_progression[i] > 0:
                dropoff = (view_progression[i] - view_progression[i + 1]) / view_progression[i]
                dropoff_rates.append(dropoff)
        
        average_dropoff = sum(dropoff_rates) / len(dropoff_rates) if dropoff_rates else 0
        
        return {
            "total_videos": len(videos),
            "average_dropoff_rate": average_dropoff,
            "engagement_consistency": self.calculate_engagement_consistency(engagement_progression),
            "optimal_length": self.recommend_playlist_length(performances),
            "flow_analysis": {
                "strong_openers": self.identify_strong_openers(performances),
                "weak_points": self.identify_weak_points(dropoff_rates),
                "ending_strength": self.analyze_ending_strength(performances)
            }
        }
    
    def generate_playlist_optimizations(
        self, 
        videos: List[Dict[str, Any]], 
        performances: List[Dict[str, Any]], 
        insights: Dict[str, Any]
    ) -> List[OptimizationSuggestion]:
        """Generate playlist-specific optimization suggestions"""
        
        suggestions = []
        
        # Order optimization
        if insights.get("average_dropoff_rate", 0) > 0.3:
            suggestions.append(OptimizationSuggestion(
                type="playlist_order",
                priority="high",
                title="Optimize Video Ordering",
                description="High drop-off rate suggests suboptimal video sequencing",
                expected_impact="20-35% improvement in playlist completion",
                implementation_effort="Medium",
                timeline="1-2 hours",
                confidence_score=0.82
            ))
        
        # Length optimization
        optimal_length = insights.get("optimal_length", 0)
        current_length = insights.get("total_videos", 0)
        
        if current_length > optimal_length * 1.5:
            suggestions.append(OptimizationSuggestion(
                type="playlist_length",
                priority="medium",
                title="Reduce Playlist Length",
                description=f"Playlist may be too long. Consider reducing from {current_length} to {optimal_length} videos",
                expected_impact="15-25% improvement in completion rate",
                implementation_effort="Low",
                timeline="30 minutes",
                confidence_score=0.70
            ))
        
        # Content flow optimization
        flow_analysis = insights.get("flow_analysis", {})
        weak_points = flow_analysis.get("weak_points", [])
        
        if weak_points:
            suggestions.append(OptimizationSuggestion(
                type="content_flow",
                priority="medium",
                title="Improve Content Flow",
                description=f"Identified {len(weak_points)} weak transition points in playlist",
                expected_impact="10-20% improvement in viewer retention",
                implementation_effort="Medium",
                timeline="2-3 hours",
                confidence_score=0.65
            ))
        
        return suggestions
    
    def calculate_engagement_consistency(self, engagement_rates: List[float]) -> float:
        """Calculate consistency of engagement across playlist"""
        
        if len(engagement_rates) < 2:
            return 1.0
        
        # Calculate coefficient of variation
        mean_engagement = sum(engagement_rates) / len(engagement_rates)
        variance = sum((x - mean_engagement) ** 2 for x in engagement_rates) / len(engagement_rates)
        std_dev = math.sqrt(variance)
        
        # Lower coefficient of variation = higher consistency
        cv = std_dev / mean_engagement if mean_engagement > 0 else 1.0
        consistency = max(0, 1 - cv)
        
        return consistency
    
    def recommend_playlist_length(self, performances: List[Dict[str, Any]]) -> int:
        """Recommend optimal playlist length based on performance data"""
        
        # Simplified logic - in real implementation, use ML model
        avg_performance = sum(
            p.get("performance_score", 0) for p in performances
        ) / len(performances) if performances else 0
        
        if avg_performance > 80:
            return min(12, len(performances))  # High-performing content can be longer
        elif avg_performance > 60:
            return min(8, len(performances))
        else:
            return min(5, len(performances))  # Low-performing content should be shorter
    
    def identify_strong_openers(self, performances: List[Dict[str, Any]]) -> List[int]:
        """Identify videos that work well as playlist openers"""
        
        strong_openers = []
        
        for i, performance in enumerate(performances):
            score = performance.get("performance_score", 0)
            metrics = performance.get("current_metrics")
            
            if metrics and score > 75:
                # Check for high engagement and good retention
                if metrics.engagement_rate > 3.0 and metrics.retention_rate > 50:
                    strong_openers.append(i)
        
        return strong_openers
    
    def identify_weak_points(self, dropoff_rates: List[float]) -> List[int]:
        """Identify positions with high drop-off rates"""
        
        weak_points = []
        
        for i, dropoff in enumerate(dropoff_rates):
            if dropoff > 0.4:  # More than 40% drop-off
                weak_points.append(i + 1)  # Position after the drop-off
        
        return weak_points
    
    def analyze_ending_strength(self, performances: List[Dict[str, Any]]) -> str:
        """Analyze how strong the playlist ending is"""
        
        if len(performances) < 3:
            return "insufficient_data"
        
        # Look at last 3 videos
        ending_performances = performances[-3:]
        ending_scores = [p.get("performance_score", 0) for p in ending_performances]
        avg_ending_score = sum(ending_scores) / len(ending_scores)
        
        if avg_ending_score > 80:
            return "strong"
        elif avg_ending_score > 60:
            return "moderate"
        else:
            return "weak"
    
    def calculate_playlist_performance_summary(self, performances: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate overall playlist performance summary"""
        
        if not performances:
            return {"error": "No performance data available"}
        
        total_views = sum(
            p.get("current_metrics", PerformanceMetrics(0, 0, 0, 0, 0, 0, 0, 0)).views 
            for p in performances
        )
        
        avg_score = sum(p.get("performance_score", 0) for p in performances) / len(performances)
        
        avg_engagement = sum(
            p.get("current_metrics", PerformanceMetrics(0, 0, 0, 0, 0, 0, 0, 0)).engagement_rate 
            for p in performances
        ) / len(performances)
        
        return {
            "total_playlist_views": total_views,
            "average_performance_score": round(avg_score, 1),
            "average_engagement_rate": round(avg_engagement, 2),
            "video_count": len(performances),
            "top_performer": max(performances, key=lambda x: x.get("performance_score", 0)),
            "optimization_opportunities": len([
                p for p in performances 
                if p.get("performance_score", 0) < 60
            ])
        }


# Create service instances
performance_optimizer = VideoPerformanceOptimizer()
playlist_optimizer = PlaylistOptimizer()