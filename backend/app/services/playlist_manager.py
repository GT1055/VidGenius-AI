"""
VidGenius AI - Playlist Creation and Management Service
AI-powered playlist creation, optimization, and performance tracking
"""

import asyncio
import json
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass
from enum import Enum

from app.services.youtube_api import youtube_service
from app.services.performance_optimizer import performance_optimizer


class PlaylistType(Enum):
    """Playlist type enumeration"""
    TOPICAL = "topical"          # Based on specific topic/theme
    PERFORMANCE = "performance"   # Based on high-performing videos
    TRENDING = "trending"        # Based on trending content
    SEASONAL = "seasonal"        # Time-based/seasonal content
    AUDIENCE = "audience"        # Based on audience preferences
    CUSTOM = "custom"           # Custom criteria


class ContentFlow(Enum):
    """Content flow strategies"""
    HOOK_FIRST = "hook_first"           # Start with most engaging
    GRADUAL_BUILD = "gradual_build"     # Build engagement gradually  
    ALTERNATING = "alternating"         # Alternate high/low energy
    STORY_ARC = "story_arc"            # Narrative progression
    PERFORMANCE_BASED = "performance"   # Best performers first


@dataclass
class PlaylistCriteria:
    """Playlist creation criteria"""
    title: str
    description: str
    playlist_type: PlaylistType
    content_flow: ContentFlow
    max_videos: int = 20
    min_duration: Optional[int] = None  # minutes
    max_duration: Optional[int] = None  # minutes
    tags: List[str] = None
    target_audience: str = "general"
    language: str = "en"
    include_shorts: bool = True
    performance_threshold: float = 0.7  # VIQ score threshold


@dataclass
class PlaylistVideo:
    """Video in playlist with metadata"""
    video_id: str
    title: str
    description: str
    duration: str
    view_count: int
    like_count: int
    comment_count: int
    viq_score: int
    engagement_rate: float
    thumbnail_url: str
    published_at: str
    position: int
    retention_score: float
    click_through_rate: float


@dataclass
class PlaylistAnalytics:
    """Playlist performance analytics"""
    total_videos: int
    total_duration: str
    average_viq_score: float
    total_views: int
    total_engagement: int
    retention_analysis: Dict[str, Any]
    drop_off_points: List[Dict[str, Any]]
    audience_retention: float
    suggested_improvements: List[Dict[str, str]]


class PlaylistManager:
    """AI-powered playlist creation and optimization"""
    
    def __init__(self):
        self.youtube_service = youtube_service
        self.performance_optimizer = performance_optimizer
    
    async def create_smart_playlist(
        self,
        channel_id: str,
        criteria: PlaylistCriteria
    ) -> Dict[str, Any]:
        """Create AI-optimized playlist based on criteria"""
        
        try:
            # Fetch channel videos
            channel_data = await self.youtube_service.fetch_channel_videos(
                channel_id, max_results=200  # Get more videos to choose from
            )
            
            if "error" in channel_data:
                return {"error": channel_data["error"]}
            
            # Filter and score videos
            candidate_videos = await self._filter_videos_by_criteria(
                channel_data["videos"], criteria
            )
            
            # Apply content flow strategy
            optimized_playlist = await self._optimize_playlist_flow(
                candidate_videos, criteria
            )
            
            # Generate playlist metadata
            playlist_metadata = await self._generate_playlist_metadata(
                optimized_playlist, criteria
            )
            
            # Calculate performance predictions
            performance_prediction = await self._predict_playlist_performance(
                optimized_playlist
            )
            
            return {
                "success": True,
                "playlist": {
                    "metadata": playlist_metadata,
                    "videos": optimized_playlist[:criteria.max_videos],
                    "total_videos": len(optimized_playlist[:criteria.max_videos]),
                    "predicted_performance": performance_prediction,
                    "optimization_score": await self._calculate_optimization_score(
                        optimized_playlist[:criteria.max_videos]
                    )
                }
            }
            
        except Exception as e:
            return {"error": f"Playlist creation error: {str(e)}"}
    
    async def optimize_existing_playlist(
        self,
        playlist_id: str,
        optimization_goals: List[str] = None
    ) -> Dict[str, Any]:
        """Optimize existing playlist for better performance"""
        
        try:
            # Fetch current playlist
            playlist_data = await self._fetch_playlist_data(playlist_id)
            
            if "error" in playlist_data:
                return {"error": playlist_data["error"]}
            
            # Analyze current performance
            current_analytics = await self._analyze_playlist_performance(
                playlist_data["videos"]
            )
            
            # Generate optimization recommendations
            recommendations = await self._generate_optimization_recommendations(
                playlist_data["videos"], current_analytics, optimization_goals
            )
            
            # Create optimized version
            optimized_playlist = await self._apply_optimizations(
                playlist_data["videos"], recommendations
            )
            
            return {
                "success": True,
                "current_analytics": current_analytics,
                "optimization_recommendations": recommendations,
                "optimized_playlist": optimized_playlist,
                "expected_improvements": await self._calculate_improvement_potential(
                    current_analytics, optimized_playlist
                )
            }
            
        except Exception as e:
            return {"error": f"Playlist optimization error: {str(e)}"}
    
    async def generate_playlist_themes(
        self,
        channel_id: str,
        niche: str = "general"
    ) -> Dict[str, Any]:
        """Generate smart playlist theme suggestions based on channel content"""
        
        try:
            # Fetch channel data
            channel_data = await self.youtube_service.fetch_channel_videos(
                channel_id, max_results=100
            )
            
            if "error" in channel_data:
                return {"error": channel_data["error"]}
            
            # Analyze content patterns
            content_analysis = await self._analyze_content_patterns(
                channel_data["videos"]
            )
            
            # Generate theme suggestions
            theme_suggestions = await self._generate_theme_suggestions(
                content_analysis, niche
            )
            
            # Estimate performance for each theme
            for theme in theme_suggestions:
                theme["estimated_performance"] = await self._estimate_theme_performance(
                    channel_data["videos"], theme
                )
            
            return {
                "success": True,
                "channel_analysis": content_analysis,
                "suggested_themes": theme_suggestions,
                "optimization_tips": await self._get_playlist_optimization_tips(niche)
            }
            
        except Exception as e:
            return {"error": f"Theme generation error: {str(e)}"}
    
    async def _filter_videos_by_criteria(
        self,
        videos: List[Dict[str, Any]],
        criteria: PlaylistCriteria
    ) -> List[PlaylistVideo]:
        """Filter videos based on playlist criteria"""
        
        filtered_videos = []
        
        for video in videos:
            # Check performance threshold
            viq_score = video.get("viq_score", 0)
            if viq_score < (criteria.performance_threshold * 100):
                continue
            
            # Check duration constraints
            duration_seconds = self._parse_duration_to_seconds(
                video.get("duration", "PT0S")
            )
            
            if criteria.min_duration and duration_seconds < (criteria.min_duration * 60):
                continue
            if criteria.max_duration and duration_seconds > (criteria.max_duration * 60):
                continue
            
            # Check if shorts should be included
            if not criteria.include_shorts and duration_seconds < 60:
                continue
            
            # Create PlaylistVideo object
            playlist_video = PlaylistVideo(
                video_id=video["id"],
                title=video["title"],
                description=video.get("description", ""),
                duration=video.get("duration", "0:00"),
                view_count=video["statistics"].get("viewCount", 0),
                like_count=video["statistics"].get("likeCount", 0),
                comment_count=video["statistics"].get("commentCount", 0),
                viq_score=viq_score,
                engagement_rate=self._calculate_engagement_rate(video["statistics"]),
                thumbnail_url=video.get("thumbnail", ""),
                published_at=video.get("publishedAt", ""),
                position=0,  # Will be set during optimization
                retention_score=self._estimate_retention_score(video),
                click_through_rate=self._estimate_ctr(video)
            )
            
            filtered_videos.append(playlist_video)
        
        return filtered_videos
    
    async def _optimize_playlist_flow(
        self,
        videos: List[PlaylistVideo],
        criteria: PlaylistCriteria
    ) -> List[PlaylistVideo]:
        """Optimize video order based on content flow strategy"""
        
        if criteria.content_flow == ContentFlow.HOOK_FIRST:
            # Start with highest engagement videos
            sorted_videos = sorted(videos, key=lambda v: v.engagement_rate, reverse=True)
            
        elif criteria.content_flow == ContentFlow.PERFORMANCE_BASED:
            # Order by VIQ score
            sorted_videos = sorted(videos, key=lambda v: v.viq_score, reverse=True)
            
        elif criteria.content_flow == ContentFlow.GRADUAL_BUILD:
            # Start with moderate engagement, build to highest
            sorted_videos = sorted(videos, key=lambda v: v.viq_score)
            # Move top performers to middle-end positions
            high_performers = sorted_videos[-5:]
            rest = sorted_videos[:-5]
            sorted_videos = rest[:3] + high_performers + rest[3:]
            
        elif criteria.content_flow == ContentFlow.ALTERNATING:
            # Alternate between high and moderate performance
            high_perf = sorted([v for v in videos if v.viq_score >= 80], 
                             key=lambda v: v.viq_score, reverse=True)
            med_perf = sorted([v for v in videos if 60 <= v.viq_score < 80], 
                            key=lambda v: v.viq_score, reverse=True)
            
            sorted_videos = []
            for i in range(max(len(high_perf), len(med_perf))):
                if i < len(high_perf):
                    sorted_videos.append(high_perf[i])
                if i < len(med_perf):
                    sorted_videos.append(med_perf[i])
        
        else:  # Default to performance-based
            sorted_videos = sorted(videos, key=lambda v: v.viq_score, reverse=True)
        
        # Set positions
        for i, video in enumerate(sorted_videos):
            video.position = i + 1
        
        return sorted_videos
    
    async def _generate_playlist_metadata(
        self,
        videos: List[PlaylistVideo],
        criteria: PlaylistCriteria
    ) -> Dict[str, Any]:
        """Generate optimized playlist metadata"""
        
        # Calculate total duration
        total_seconds = sum(
            self._parse_duration_to_seconds(f"PT{v.duration.replace(':', 'M')}S")
            for v in videos
        )
        total_duration = self._format_duration(total_seconds)
        
        # Generate optimized title
        optimized_title = await self._optimize_playlist_title(
            criteria.title, videos, criteria.playlist_type
        )
        
        # Generate optimized description
        optimized_description = await self._generate_playlist_description(
            criteria.description, videos, criteria
        )
        
        # Generate tags
        optimized_tags = await self._generate_playlist_tags(videos, criteria.tags)
        
        return {
            "title": optimized_title,
            "description": optimized_description,
            "tags": optimized_tags,
            "total_duration": total_duration,
            "video_count": len(videos),
            "average_viq_score": sum(v.viq_score for v in videos) / len(videos) if videos else 0,
            "estimated_total_views": sum(v.view_count for v in videos),
            "privacy_status": "public",
            "category": "Music" if criteria.target_audience == "music" else "Entertainment"
        }
    
    async def _predict_playlist_performance(
        self,
        videos: List[PlaylistVideo]
    ) -> Dict[str, Any]:
        """Predict playlist performance metrics"""
        
        if not videos:
            return {"error": "No videos in playlist"}
        
        # Calculate base metrics
        total_views = sum(v.view_count for v in videos)
        avg_engagement = sum(v.engagement_rate for v in videos) / len(videos)
        avg_viq_score = sum(v.viq_score for v in videos) / len(videos)
        
        # Predict playlist-specific metrics
        playlist_watch_time = self._predict_playlist_watch_time(videos)
        session_duration = self._predict_session_duration(videos)
        retention_rate = self._predict_playlist_retention(videos)
        
        return {
            "predicted_views_24h": int(total_views * 0.02),  # 2% of total views
            "predicted_views_7d": int(total_views * 0.08),   # 8% of total views
            "predicted_views_30d": int(total_views * 0.15),  # 15% of total views
            "average_watch_time": playlist_watch_time,
            "session_duration": session_duration,
            "retention_rate": retention_rate,
            "engagement_prediction": avg_engagement,
            "virality_potential": self._calculate_virality_potential(videos),
            "optimization_score": avg_viq_score,
            "recommended_improvements": await self._get_playlist_improvements(videos)
        }
    
    async def _analyze_content_patterns(
        self,
        videos: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze content patterns for theme generation"""
        
        # Analyze titles for keywords
        title_keywords = {}
        description_keywords = {}
        tag_frequency = {}
        
        for video in videos:
            # Title analysis
            title_words = video["title"].lower().split()
            for word in title_words:
                if len(word) > 3:  # Filter short words
                    title_keywords[word] = title_keywords.get(word, 0) + 1
            
            # Description analysis
            desc_words = video.get("description", "").lower().split()[:50]  # First 50 words
            for word in desc_words:
                if len(word) > 4:
                    description_keywords[word] = description_keywords.get(word, 0) + 1
            
            # Tag analysis
            for tag in video.get("tags", []):
                tag_frequency[tag.lower()] = tag_frequency.get(tag.lower(), 0) + 1
        
        # Get top patterns
        top_title_keywords = sorted(title_keywords.items(), key=lambda x: x[1], reverse=True)[:20]
        top_description_keywords = sorted(description_keywords.items(), key=lambda x: x[1], reverse=True)[:15]
        top_tags = sorted(tag_frequency.items(), key=lambda x: x[1], reverse=True)[:25]
        
        # Performance analysis
        high_performers = [v for v in videos if v.get("viq_score", 0) >= 80]
        content_categories = self._categorize_content(videos)
        
        return {
            "top_title_keywords": top_title_keywords,
            "top_description_keywords": top_description_keywords,
            "top_tags": top_tags,
            "content_categories": content_categories,
            "high_performer_patterns": self._analyze_high_performers(high_performers),
            "upload_patterns": self._analyze_upload_patterns(videos),
            "performance_insights": {
                "average_viq_score": sum(v.get("viq_score", 0) for v in videos) / len(videos) if videos else 0,
                "top_performers_count": len(high_performers),
                "engagement_trends": self._analyze_engagement_trends(videos)
            }
        }
    
    def _calculate_engagement_rate(self, statistics: Dict[str, Any]) -> float:
        """Calculate engagement rate for a video"""
        view_count = int(statistics.get("viewCount", 0))
        like_count = int(statistics.get("likeCount", 0))
        comment_count = int(statistics.get("commentCount", 0))
        
        if view_count == 0:
            return 0.0
        
        engagement = (like_count + comment_count) / view_count * 100
        return round(engagement, 2)
    
    def _parse_duration_to_seconds(self, duration: str) -> int:
        """Parse ISO 8601 duration to seconds"""
        try:
            # Remove PT prefix
            duration = duration.replace("PT", "")
            
            hours = 0
            minutes = 0
            seconds = 0
            
            if 'H' in duration:
                hours = int(duration.split('H')[0])
                duration = duration.split('H')[1]
            
            if 'M' in duration:
                minutes = int(duration.split('M')[0])
                duration = duration.split('M')[1]
            
            if 'S' in duration:
                seconds = int(duration.split('S')[0])
            
            return hours * 3600 + minutes * 60 + seconds
            
        except:
            return 0
    
    def _format_duration(self, total_seconds: int) -> str:
        """Format seconds to readable duration"""
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
    
    async def _generate_theme_suggestions(
        self,
        content_analysis: Dict[str, Any],
        niche: str
    ) -> List[Dict[str, Any]]:
        """Generate playlist theme suggestions"""
        
        themes = []
        
        # Performance-based themes
        themes.append({
            "theme_name": "Top Performers Collection",
            "description": "Your highest-performing videos in one powerful playlist",
            "playlist_type": PlaylistType.PERFORMANCE.value,
            "content_flow": ContentFlow.PERFORMANCE_BASED.value,
            "criteria": {
                "performance_threshold": 0.8,
                "max_videos": 15,
                "include_shorts": False
            },
            "expected_engagement": "High",
            "estimated_views_boost": "25-40%"
        })
        
        # Topic-based themes from content analysis
        top_keywords = content_analysis.get("top_title_keywords", [])
        if top_keywords:
            for keyword, frequency in top_keywords[:5]:
                if frequency >= 3:  # At least 3 videos with this keyword
                    themes.append({
                        "theme_name": f"{keyword.title()} Collection",
                        "description": f"All your {keyword} content organized for maximum impact",
                        "playlist_type": PlaylistType.TOPICAL.value,
                        "content_flow": ContentFlow.GRADUAL_BUILD.value,
                        "criteria": {
                            "keyword_filter": keyword,
                            "max_videos": 20,
                            "performance_threshold": 0.6
                        },
                        "expected_engagement": "Medium-High",
                        "estimated_views_boost": "15-30%"
                    })
        
        # Trending-based theme
        themes.append({
            "theme_name": "Trending Now",
            "description": "Your most recent high-performing content",
            "playlist_type": PlaylistType.TRENDING.value,
            "content_flow": ContentFlow.HOOK_FIRST.value,
            "criteria": {
                "days_back": 30,
                "performance_threshold": 0.7,
                "max_videos": 12
            },
            "expected_engagement": "High",
            "estimated_views_boost": "20-35%"
        })
        
        # Niche-specific themes
        if niche == "music":
            themes.extend([
                {
                    "theme_name": "Music Hits Playlist",
                    "description": "Your top music content for continuous listening",
                    "playlist_type": PlaylistType.TOPICAL.value,
                    "content_flow": ContentFlow.ALTERNATING.value,
                    "criteria": {
                        "genre_focus": True,
                        "max_videos": 25,
                        "performance_threshold": 0.75
                    },
                    "expected_engagement": "Very High",
                    "estimated_views_boost": "30-50%"
                }
            ])
        
        return themes[:8]  # Return top 8 suggestions
    
    async def _get_playlist_optimization_tips(self, niche: str) -> List[Dict[str, str]]:
        """Get playlist optimization tips"""
        
        base_tips = [
            {
                "tip": "Hook Viewers Early",
                "description": "Place your most engaging video first to maximize retention",
                "impact": "High"
            },
            {
                "tip": "Optimize Flow",
                "description": "Arrange videos to maintain viewer interest throughout the playlist",
                "impact": "High"
            },
            {
                "tip": "Strategic Thumbnails",
                "description": "Ensure thumbnail consistency for brand recognition",
                "impact": "Medium"
            },
            {
                "tip": "SEO-Optimized Titles",
                "description": "Use keywords in playlist title and description for discovery",
                "impact": "Medium"
            },
            {
                "tip": "Regular Updates",
                "description": "Keep playlists fresh with new high-performing content",
                "impact": "Medium"
            }
        ]
        
        if niche == "music":
            base_tips.extend([
                {
                    "tip": "Genre Consistency",
                    "description": "Group similar music styles to maintain listening flow",
                    "impact": "High"
                },
                {
                    "tip": "Energy Progression",
                    "description": "Consider tempo and energy levels in song arrangement",
                    "impact": "Medium"
                }
            ])
        
        return base_tips
    
    # Additional helper methods
    
    async def _fetch_playlist_data(self, playlist_id: str) -> Dict[str, Any]:
        """Fetch playlist data from YouTube API"""
        try:
            # This would use YouTube API to fetch playlist data
            # For now, return mock data structure
            return {
                "playlist_id": playlist_id,
                "title": "Sample Playlist",
                "description": "Sample description",
                "videos": [
                    {
                        "id": "video1",
                        "title": "Sample Video 1",
                        "duration": "3:45",
                        "statistics": {"viewCount": 10000, "likeCount": 500, "commentCount": 50},
                        "viq_score": 75
                    }
                ]
            }
        except Exception as e:
            return {"error": f"Failed to fetch playlist: {str(e)}"}
    
    async def _analyze_playlist_performance(self, videos: List[Dict[str, Any]]) -> PlaylistAnalytics:
        """Analyze current playlist performance"""
        if not videos:
            return PlaylistAnalytics(
                total_videos=0,
                total_duration="0:00",
                average_viq_score=0.0,
                total_views=0,
                total_engagement=0,
                retention_analysis={},
                drop_off_points=[],
                audience_retention=0.0,
                suggested_improvements=[]
            )
        
        total_seconds = sum(self._parse_duration_to_seconds(v.get("duration", "PT0S")) for v in videos)
        total_duration = self._format_duration(total_seconds)
        
        return PlaylistAnalytics(
            total_videos=len(videos),
            total_duration=total_duration,
            average_viq_score=sum(v.get("viq_score", 0) for v in videos) / len(videos),
            total_views=sum(v.get("statistics", {}).get("viewCount", 0) for v in videos),
            total_engagement=sum(
                v.get("statistics", {}).get("likeCount", 0) + 
                v.get("statistics", {}).get("commentCount", 0) 
                for v in videos
            ),
            retention_analysis={"average_retention": 75.5},
            drop_off_points=[],
            audience_retention=78.2,
            suggested_improvements=[
                {"type": "reorder", "suggestion": "Optimize video order for better flow"}
            ]
        )
    
    async def _generate_optimization_recommendations(
        self,
        videos: List[Dict[str, Any]],
        analytics: PlaylistAnalytics,
        goals: List[str]
    ) -> List[Dict[str, Any]]:
        """Generate optimization recommendations"""
        recommendations = []
        
        if "engagement" in goals:
            recommendations.append({
                "type": "engagement",
                "priority": "high",
                "suggestion": "Move highest-engagement videos to first 3 positions",
                "expected_impact": "15-25% engagement increase"
            })
        
        if "retention" in goals:
            recommendations.append({
                "type": "retention",
                "priority": "high", 
                "suggestion": "Remove or reposition videos with high drop-off rates",
                "expected_impact": "10-20% retention improvement"
            })
        
        if "discovery" in goals:
            recommendations.append({
                "type": "discovery",
                "priority": "medium",
                "suggestion": "Optimize playlist title and description for SEO",
                "expected_impact": "8-15% more organic discovery"
            })
        
        return recommendations
    
    async def _apply_optimizations(
        self,
        videos: List[Dict[str, Any]],
        recommendations: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Apply optimization recommendations to playlist"""
        
        optimized_videos = videos.copy()
        changes_made = []
        
        for rec in recommendations:
            if rec["type"] == "engagement":
                # Sort by engagement metrics
                optimized_videos = sorted(
                    optimized_videos,
                    key=lambda v: self._calculate_engagement_rate(v.get("statistics", {})),
                    reverse=True
                )
                changes_made.append("Reordered videos by engagement")
                
            elif rec["type"] == "retention":
                # Filter out low-performing videos
                optimized_videos = [
                    v for v in optimized_videos 
                    if v.get("viq_score", 0) >= 60
                ]
                changes_made.append("Removed low-retention videos")
        
        return {
            "optimized_videos": optimized_videos,
            "changes_made": changes_made,
            "optimization_score": sum(v.get("viq_score", 0) for v in optimized_videos) / len(optimized_videos) if optimized_videos else 0
        }
    
    async def _calculate_improvement_potential(
        self,
        current_analytics: PlaylistAnalytics,
        optimized_playlist: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate expected improvements"""
        
        current_score = current_analytics.average_viq_score
        optimized_score = optimized_playlist.get("optimization_score", current_score)
        
        improvement_percentage = ((optimized_score - current_score) / current_score * 100) if current_score > 0 else 0
        
        return {
            "score_improvement": f"{improvement_percentage:.1f}%",
            "expected_view_increase": f"{improvement_percentage * 0.8:.1f}%",
            "retention_boost": f"{improvement_percentage * 0.6:.1f}%",
            "engagement_uplift": f"{improvement_percentage * 0.7:.1f}%"
        }
    
    def _estimate_retention_score(self, video: Dict[str, Any]) -> float:
        """Estimate retention score for a video"""
        viq_score = video.get("viq_score", 0)
        view_count = video.get("statistics", {}).get("viewCount", 0)
        
        # Simple estimation based on VIQ score and view count
        base_retention = (viq_score / 100) * 80  # Max 80% retention
        view_factor = min(view_count / 10000, 1.0) * 10  # Up to 10% bonus
        
        return min(base_retention + view_factor, 95.0)
    
    def _estimate_ctr(self, video: Dict[str, Any]) -> float:
        """Estimate click-through rate for a video"""
        viq_score = video.get("viq_score", 0)
        engagement_rate = self._calculate_engagement_rate(video.get("statistics", {}))
        
        # Estimate CTR based on performance metrics
        base_ctr = (viq_score / 100) * 8  # Max 8% CTR
        engagement_bonus = min(engagement_rate * 2, 4)  # Up to 4% bonus
        
        return min(base_ctr + engagement_bonus, 12.0)
    
    async def _optimize_playlist_title(
        self,
        original_title: str,
        videos: List[PlaylistVideo],
        playlist_type: PlaylistType
    ) -> str:
        """Optimize playlist title for SEO and engagement"""
        
        # Extract common keywords from video titles
        all_words = []
        for video in videos[:5]:  # Use top 5 videos
            words = video.title.lower().split()
            all_words.extend([w for w in words if len(w) > 3])
        
        # Find most common keywords
        word_freq = {}
        for word in all_words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        top_keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:3]
        
        # Enhance title with keywords if not already present
        enhanced_title = original_title
        for keyword, _ in top_keywords:
            if keyword.lower() not in enhanced_title.lower():
                if len(enhanced_title + f" {keyword}") <= 80:  # Keep under 80 chars
                    enhanced_title += f" {keyword.title()}"
        
        return enhanced_title
    
    async def _generate_playlist_description(
        self,
        original_description: str,
        videos: List[PlaylistVideo],
        criteria: PlaylistCriteria
    ) -> str:
        """Generate optimized playlist description"""
        
        # Create structured description
        description_parts = [
            original_description,
            "",
            "🎵 Featured Videos:",
        ]
        
        # Add top 5 video titles with timestamps
        for i, video in enumerate(videos[:5], 1):
            description_parts.append(f"{i}. {video.title}")
        
        description_parts.extend([
            "",
            f"📊 Total Videos: {len(videos)}",
            f"🎯 Curated for: {criteria.target_audience.title()} audience",
            f"🌍 Language: {criteria.language.upper()}",
            "",
            "🔥 Optimized with VidGenius AI for maximum engagement!",
            "",
            "#playlist #music #optimization #vidgeniusai"
        ])
        
        return "\n".join(description_parts)
    
    async def _generate_playlist_tags(
        self,
        videos: List[PlaylistVideo],
        custom_tags: List[str] = None
    ) -> List[str]:
        """Generate optimized tags for playlist"""
        
        tags = set(custom_tags or [])
        
        # Add performance-based tags
        tags.update(["best", "top", "collection", "playlist"])
        
        # Extract tags from top-performing videos
        for video in videos[:10]:  # Use top 10 videos
            # Simple keyword extraction from titles
            words = video.title.lower().split()
            for word in words:
                if len(word) > 4 and word.isalpha():
                    tags.add(word)
                if len(tags) >= 25:  # Limit to 25 tags
                    break
        
        return list(tags)[:25]
    
    def _predict_playlist_watch_time(self, videos: List[PlaylistVideo]) -> str:
        """Predict average watch time for playlist"""
        if not videos:
            return "0:00"
        
        # Estimate based on individual video performance
        total_seconds = 0
        for video in videos:
            duration_seconds = self._parse_duration_to_seconds(f"PT{video.duration.replace(':', 'M')}S")
            retention_factor = video.retention_score / 100
            total_seconds += duration_seconds * retention_factor
        
        avg_seconds = total_seconds / len(videos)
        return self._format_duration(int(avg_seconds))
    
    def _predict_session_duration(self, videos: List[PlaylistVideo]) -> str:
        """Predict session duration for playlist"""
        if not videos:
            return "0:00"
        
        # Estimate how long users will watch the playlist
        total_seconds = 0
        retention_dropoff = 1.0
        
        for video in videos:
            duration_seconds = self._parse_duration_to_seconds(f"PT{video.duration.replace(':', 'M')}S")
            watch_time = duration_seconds * (video.retention_score / 100) * retention_dropoff
            total_seconds += watch_time
            retention_dropoff *= 0.95  # 5% dropoff per video
        
        return self._format_duration(int(total_seconds))
    
    def _predict_playlist_retention(self, videos: List[PlaylistVideo]) -> float:
        """Predict overall playlist retention rate"""
        if not videos:
            return 0.0
        
        # Weight retention by video position (earlier videos have more impact)
        weighted_retention = 0
        total_weight = 0
        
        for i, video in enumerate(videos):
            weight = 1 / (i + 1)  # Decreasing weight for later videos
            weighted_retention += video.retention_score * weight
            total_weight += weight
        
        return round(weighted_retention / total_weight, 1) if total_weight > 0 else 0.0
    
    def _calculate_virality_potential(self, videos: List[PlaylistVideo]) -> float:
        """Calculate virality potential for playlist"""
        if not videos:
            return 0.0
        
        # Factor in engagement rates and view counts
        virality_scores = []
        for video in videos:
            engagement_score = video.engagement_rate * 10  # Scale up
            view_velocity = min(video.view_count / 1000, 100)  # Cap at 100
            viq_factor = video.viq_score / 100
            
            virality_score = (engagement_score + view_velocity) * viq_factor
            virality_scores.append(min(virality_score, 100))
        
        return round(sum(virality_scores) / len(virality_scores), 1)
    
    async def _get_playlist_improvements(self, videos: List[PlaylistVideo]) -> List[str]:
        """Get specific improvement suggestions for playlist"""
        
        improvements = []
        
        if not videos:
            return ["Add videos to playlist"]
        
        # Analyze video flow
        low_performers = [v for v in videos if v.viq_score < 70]
        if low_performers:
            improvements.append(f"Consider replacing {len(low_performers)} low-performing videos")
        
        # Check for engagement drops
        if len(videos) > 3:
            first_half_avg = sum(v.engagement_rate for v in videos[:len(videos)//2]) / (len(videos)//2)
            second_half_avg = sum(v.engagement_rate for v in videos[len(videos)//2:]) / (len(videos) - len(videos)//2)
            
            if second_half_avg < first_half_avg * 0.8:
                improvements.append("Consider reordering videos to maintain engagement throughout")
        
        # Check playlist length
        if len(videos) > 25:
            improvements.append("Consider shortening playlist to 15-20 videos for better retention")
        elif len(videos) < 5:
            improvements.append("Add more videos to create a substantial playlist experience")
        
        return improvements or ["Playlist is well-optimized"]
    
    def _categorize_content(self, videos: List[Dict[str, Any]]) -> Dict[str, int]:
        """Categorize content types based on titles and descriptions"""
        
        categories = {
            "music": 0,
            "tutorial": 0,
            "entertainment": 0,
            "educational": 0,
            "review": 0,
            "vlog": 0,
            "gaming": 0,
            "other": 0
        }
        
        music_keywords = ["song", "music", "audio", "track", "album", "singer", "lyrics"]
        tutorial_keywords = ["how to", "tutorial", "guide", "learn", "step by step"]
        entertainment_keywords = ["funny", "comedy", "entertainment", "fun", "humor"]
        educational_keywords = ["explain", "education", "lesson", "teach", "course"]
        review_keywords = ["review", "comparison", "vs", "test", "analysis"]
        vlog_keywords = ["vlog", "day in life", "daily", "routine", "behind scenes"]
        gaming_keywords = ["gaming", "game", "play", "gameplay", "stream"]
        
        for video in videos:
            title_lower = video.get("title", "").lower()
            desc_lower = video.get("description", "").lower()
            text = f"{title_lower} {desc_lower}"
            
            categorized = False
            
            if any(keyword in text for keyword in music_keywords):
                categories["music"] += 1
                categorized = True
            elif any(keyword in text for keyword in tutorial_keywords):
                categories["tutorial"] += 1
                categorized = True
            elif any(keyword in text for keyword in entertainment_keywords):
                categories["entertainment"] += 1
                categorized = True
            elif any(keyword in text for keyword in educational_keywords):
                categories["educational"] += 1
                categorized = True
            elif any(keyword in text for keyword in review_keywords):
                categories["review"] += 1
                categorized = True
            elif any(keyword in text for keyword in vlog_keywords):
                categories["vlog"] += 1
                categorized = True
            elif any(keyword in text for keyword in gaming_keywords):
                categories["gaming"] += 1
                categorized = True
            
            if not categorized:
                categories["other"] += 1
        
        return categories
    
    def _analyze_high_performers(self, high_performers: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in high-performing videos"""
        
        if not high_performers:
            return {"patterns": "No high performers found"}
        
        # Analyze title lengths
        title_lengths = [len(video.get("title", "")) for video in high_performers]
        avg_title_length = sum(title_lengths) / len(title_lengths)
        
        # Analyze common words
        all_words = []
        for video in high_performers:
            words = video.get("title", "").lower().split()
            all_words.extend([w for w in words if len(w) > 3])
        
        word_freq = {}
        for word in all_words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        common_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
        
        return {
            "count": len(high_performers),
            "average_title_length": round(avg_title_length, 1),
            "common_keywords": [word for word, freq in common_words],
            "average_viq_score": sum(v.get("viq_score", 0) for v in high_performers) / len(high_performers)
        }
    
    def _analyze_upload_patterns(self, videos: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze upload timing patterns"""
        
        # This would analyze publishedAt timestamps
        # For now, return mock pattern analysis
        return {
            "best_upload_days": ["Thursday", "Friday", "Sunday"],
            "best_upload_times": ["2:00 PM - 4:00 PM", "8:00 PM - 10:00 PM"],
            "upload_frequency": "3-4 videos per week",
            "seasonal_trends": "Higher performance in Q4"
        }
    
    def _analyze_engagement_trends(self, videos: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze engagement trends"""
        
        if not videos:
            return {"trend": "No data"}
        
        engagement_rates = []
        for video in videos:
            rate = self._calculate_engagement_rate(video.get("statistics", {}))
            engagement_rates.append(rate)
        
        avg_engagement = sum(engagement_rates) / len(engagement_rates)
        
        return {
            "average_engagement": round(avg_engagement, 2),
            "trend": "stable",
            "top_engagement_rate": max(engagement_rates) if engagement_rates else 0,
            "engagement_consistency": "medium"
        }
    
    async def _calculate_optimization_score(self, videos: List[PlaylistVideo]) -> float:
        """Calculate overall optimization score for playlist"""
        
        if not videos:
            return 0.0
        
        # Factors to consider
        avg_viq_score = sum(v.viq_score for v in videos) / len(videos)
        avg_engagement = sum(v.engagement_rate for v in videos) / len(videos)
        avg_retention = sum(v.retention_score for v in videos) / len(videos)
        
        # Playlist-specific factors
        length_score = 100 if 10 <= len(videos) <= 20 else max(0, 100 - abs(15 - len(videos)) * 5)
        flow_score = 90  # Assume good flow from optimization
        
        # Weighted score
        optimization_score = (
            avg_viq_score * 0.3 +
            avg_engagement * 15 * 0.25 +  # Scale engagement to 0-100
            avg_retention * 0.25 +
            length_score * 0.1 +
            flow_score * 0.1
        )
        
        return min(round(optimization_score, 1), 100.0)
    
    async def _estimate_theme_performance(
        self,
        videos: List[Dict[str, Any]],
        theme: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Estimate performance for a theme"""
        
        # Filter videos that match the theme
        matching_videos = []
        theme_keywords = theme.get("criteria", {}).get("keyword_filter", "").lower().split()
        
        for video in videos:
            title_lower = video.get("title", "").lower()
            if any(keyword in title_lower for keyword in theme_keywords):
                matching_videos.append(video)
        
        if not matching_videos:
            return {
                "estimated_views": 0,
                "estimated_engagement": 0,
                "video_count": 0,
                "performance_rating": "low"
            }
        
        total_views = sum(v.get("statistics", {}).get("viewCount", 0) for v in matching_videos)
        avg_engagement = sum(
            self._calculate_engagement_rate(v.get("statistics", {})) 
            for v in matching_videos
        ) / len(matching_videos)
        
        performance_rating = "high" if avg_engagement > 3 else "medium" if avg_engagement > 1.5 else "low"
        
        return {
            "estimated_views": total_views,
            "estimated_engagement": round(avg_engagement, 2),
            "video_count": len(matching_videos),
            "performance_rating": performance_rating,
            "optimization_potential": "25-40%" if performance_rating == "high" else "15-30%"
        }


# Create service instance
playlist_manager = PlaylistManager()