"""
VidGenius AI - Comprehensive YouTube Data API v3 Integration
Complete YouTube analytics, competitor analysis, and trending insights
"""

import asyncio
import httpx
from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime, timedelta
import json
import re
from urllib.parse import urlparse, parse_qs
from app.core.config import settings

class YouTubeDataAPI:
    """Complete YouTube Data API v3 service for VidGenius AI"""
    
    def __init__(self):
        self.api_key = settings.YOUTUBE_API_KEY
        self.base_url = "https://www.googleapis.com/youtube/v3"
        self.quota_cost = 0  # Track API quota usage
        
    def is_configured(self) -> bool:
        """Check if YouTube API is properly configured"""
        return self.api_key and self.api_key != "your_youtube_api_key_here"
    
    def extract_video_id(self, url: str) -> Optional[str]:
        """Extract video ID from various YouTube URL formats"""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
            r'youtube\.com\/v\/([^&\n?#]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    def extract_channel_id(self, url: str) -> Optional[str]:
        """Extract channel ID from YouTube channel URL"""
        patterns = [
            r'youtube\.com\/channel\/([^\/\n?#]+)',
            r'youtube\.com\/c\/([^\/\n?#]+)',
            r'youtube\.com\/user\/([^\/\n?#]+)',
            r'youtube\.com\/@([^\/\n?#]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    async def get_video_details(
        self,
        video_id: str,
        include_stats: bool = True
    ) -> Dict[str, Any]:
        """Get comprehensive video details"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            parts = ["snippet", "contentDetails"]
            if include_stats:
                parts.append("statistics")
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/videos",
                    params={
                        "key": self.api_key,
                        "id": video_id,
                        "part": ",".join(parts)
                    }
                )
                
                self.quota_cost += 1
                
                if response.status_code != 200:
                    return {"error": f"API error: {response.status_code}"}
                
                data = response.json()
                
                if not data.get("items"):
                    return {"error": "Video not found"}
                
                video = data["items"][0]
                
                # Process and enhance video data
                processed_video = await self._process_video_data(video)
                
                return {
                    "success": True,
                    "video": processed_video,
                    "quota_used": self.quota_cost
                }
                
        except Exception as e:
            return {"error": f"Failed to fetch video details: {str(e)}"}
    
    async def get_channel_analytics(
        self,
        channel_id: str,
        max_videos: int = 50
    ) -> Dict[str, Any]:
        """Get comprehensive channel analytics"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            async with httpx.AsyncClient() as client:
                # Get channel details
                channel_response = await client.get(
                    f"{self.base_url}/channels",
                    params={
                        "key": self.api_key,
                        "id": channel_id,
                        "part": "snippet,statistics,contentDetails,brandingSettings"
                    }
                )
                
                self.quota_cost += 1
                
                if channel_response.status_code != 200:
                    return {"error": "Channel not found"}
                
                channel_data = channel_response.json()
                
                if not channel_data.get("items"):
                    return {"error": "Channel not found"}
                
                channel = channel_data["items"][0]
                
                # Get recent videos
                uploads_playlist_id = channel["contentDetails"]["relatedPlaylists"]["uploads"]
                
                videos_response = await client.get(
                    f"{self.base_url}/playlistItems",
                    params={
                        "key": self.api_key,
                        "playlistId": uploads_playlist_id,
                        "part": "snippet,contentDetails",
                        "maxResults": max_videos,
                        "order": "date"
                    }
                )
                
                self.quota_cost += 1
                
                if videos_response.status_code == 200:
                    videos_data = videos_response.json()
                    video_ids = [item["contentDetails"]["videoId"] for item in videos_data.get("items", [])]
                    
                    # Get detailed stats for videos
                    if video_ids:
                        video_stats = await self._get_multiple_video_stats(video_ids)
                    else:
                        video_stats = []
                else:
                    video_stats = []
                
                # Process channel analytics
                analytics = await self._process_channel_analytics(channel, video_stats)
                
                return {
                    "success": True,
                    "channel_analytics": analytics,
                    "quota_used": self.quota_cost
                }
                
        except Exception as e:
            return {"error": f"Failed to fetch channel analytics: {str(e)}"}
    
    async def search_videos(
        self,
        query: str,
        max_results: int = 20,
        order: str = "relevance",
        published_after: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Search for videos with detailed analytics"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "key": self.api_key,
                    "q": query,
                    "part": "snippet",
                    "type": "video",
                    "maxResults": max_results,
                    "order": order
                }
                
                if published_after:
                    params["publishedAfter"] = published_after.isoformat() + "Z"
                
                response = await client.get(
                    f"{self.base_url}/search",
                    params=params
                )
                
                self.quota_cost += 100  # Search costs 100 quota units
                
                if response.status_code != 200:
                    return {"error": f"Search failed: {response.status_code}"}
                
                data = response.json()
                video_ids = [item["id"]["videoId"] for item in data.get("items", [])]
                
                # Get detailed stats for found videos
                if video_ids:
                    detailed_videos = await self._get_multiple_video_stats(video_ids)
                else:
                    detailed_videos = []
                
                return {
                    "success": True,
                    "search_results": {
                        "query": query,
                        "total_results": data.get("pageInfo", {}).get("totalResults", 0),
                        "videos": detailed_videos
                    },
                    "quota_used": self.quota_cost
                }
                
        except Exception as e:
            return {"error": f"Video search failed: {str(e)}"}
    
    async def get_trending_videos(
        self,
        region_code: str = "US",
        category_id: Optional[str] = None,
        max_results: int = 50
    ) -> Dict[str, Any]:
        """Get trending videos for competitive analysis"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "key": self.api_key,
                    "part": "snippet,statistics",
                    "chart": "mostPopular",
                    "regionCode": region_code,
                    "maxResults": max_results
                }
                
                if category_id:
                    params["videoCategoryId"] = category_id
                
                response = await client.get(
                    f"{self.base_url}/videos",
                    params=params
                )
                
                self.quota_cost += 1
                
                if response.status_code != 200:
                    return {"error": f"Failed to fetch trending videos: {response.status_code}"}
                
                data = response.json()
                
                # Process trending videos
                trending_videos = []
                for video in data.get("items", []):
                    processed_video = await self._process_video_data(video)
                    trending_videos.append(processed_video)
                
                # Analyze trending patterns
                trending_analysis = await self._analyze_trending_patterns(trending_videos)
                
                return {
                    "success": True,
                    "trending_analysis": trending_analysis,
                    "quota_used": self.quota_cost
                }
                
        except Exception as e:
            return {"error": f"Failed to fetch trending videos: {str(e)}"}
    
    async def get_competitor_analysis(
        self,
        competitor_channels: List[str],
        analysis_days: int = 30
    ) -> Dict[str, Any]:
        """Comprehensive competitor analysis"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            competitor_data = []
            
            for channel_id in competitor_channels:
                channel_analytics = await self.get_channel_analytics(channel_id, 20)
                if channel_analytics.get("success"):
                    competitor_data.append(channel_analytics["channel_analytics"])
            
            # Analyze competitor patterns
            analysis = await self._analyze_competitor_patterns(competitor_data)
            
            return {
                "success": True,
                "competitor_analysis": analysis,
                "analyzed_channels": len(competitor_data),
                "quota_used": self.quota_cost
            }
            
        except Exception as e:
            return {"error": f"Competitor analysis failed: {str(e)}"}
    
    async def get_keyword_opportunities(
        self,
        base_keyword: str,
        max_suggestions: int = 20
    ) -> Dict[str, Any]:
        """Find keyword opportunities based on search volume and competition"""
        
        if not self.is_configured():
            return {"error": "YouTube API key not configured"}
        
        try:
            # Generate keyword variations
            keyword_variations = await self._generate_keyword_variations(base_keyword)
            
            opportunities = []
            
            for keyword in keyword_variations[:max_suggestions]:
                # Search for each keyword to analyze competition
                search_results = await self.search_videos(keyword, max_results=10)
                
                if search_results.get("success"):
                    videos = search_results["search_results"]["videos"]
                    
                    # Analyze competition level
                    competition_analysis = await self._analyze_keyword_competition(keyword, videos)
                    opportunities.append(competition_analysis)
            
            return {
                "success": True,
                "base_keyword": base_keyword,
                "keyword_opportunities": opportunities,
                "quota_used": self.quota_cost
            }
            
        except Exception as e:
            return {"error": f"Keyword analysis failed: {str(e)}"}
    
    async def get_video_seo_score(
        self,
        video_id: str
    ) -> Dict[str, Any]:
        """Calculate comprehensive SEO score for a video"""
        
        video_details = await self.get_video_details(video_id, include_stats=True)
        
        if not video_details.get("success"):
            return video_details
        
        video = video_details["video"]
        
        # Calculate SEO score components
        seo_analysis = {
            "title_score": await self._analyze_title_seo(video["title"]),
            "description_score": await self._analyze_description_seo(video["description"]),
            "tags_score": await self._analyze_tags_seo(video["tags"]),
            "thumbnail_score": await self._analyze_thumbnail_seo(video["thumbnail_url"]),
            "engagement_score": await self._calculate_engagement_score(video["statistics"]),
            "optimization_suggestions": []
        }
        
        # Calculate overall SEO score
        overall_score = (
            seo_analysis["title_score"] * 0.25 +
            seo_analysis["description_score"] * 0.20 +
            seo_analysis["tags_score"] * 0.15 +
            seo_analysis["thumbnail_score"] * 0.25 +
            seo_analysis["engagement_score"] * 0.15
        )
        
        # Generate optimization suggestions
        suggestions = await self._generate_seo_suggestions(seo_analysis, video)
        seo_analysis["optimization_suggestions"] = suggestions
        
        return {
            "success": True,
            "video_id": video_id,
            "overall_seo_score": round(overall_score, 2),
            "seo_breakdown": seo_analysis,
            "grade": self._get_seo_grade(overall_score),
            "quota_used": self.quota_cost
        }
    
    # Helper methods
    
    async def _get_multiple_video_stats(self, video_ids: List[str]) -> List[Dict[str, Any]]:
        """Get statistics for multiple videos"""
        
        if not video_ids:
            return []
        
        try:
            # YouTube API allows up to 50 video IDs per request
            batch_size = 50
            all_videos = []
            
            for i in range(0, len(video_ids), batch_size):
                batch_ids = video_ids[i:i + batch_size]
                
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        f"{self.base_url}/videos",
                        params={
                            "key": self.api_key,
                            "id": ",".join(batch_ids),
                            "part": "snippet,statistics,contentDetails"
                        }
                    )
                    
                    self.quota_cost += 1
                    
                    if response.status_code == 200:
                        data = response.json()
                        for video in data.get("items", []):
                            processed_video = await self._process_video_data(video)
                            all_videos.append(processed_video)
            
            return all_videos
            
        except Exception as e:
            return []
    
    async def _process_video_data(self, video: Dict[str, Any]) -> Dict[str, Any]:
        """Process and enhance raw video data from YouTube API"""
        
        snippet = video.get("snippet", {})
        stats = video.get("statistics", {})
        content_details = video.get("contentDetails", {})
        
        # Parse duration
        duration_iso = content_details.get("duration", "")
        duration_seconds = self._parse_duration(duration_iso)
        
        # Calculate engagement metrics
        views = int(stats.get("viewCount", 0))
        likes = int(stats.get("likeCount", 0))
        comments = int(stats.get("commentCount", 0))
        
        engagement_rate = ((likes + comments) / views * 100) if views > 0 else 0
        
        # Extract tags
        tags = snippet.get("tags", [])
        
        return {
            "video_id": video["id"],
            "title": snippet.get("title", ""),
            "description": snippet.get("description", ""),
            "channel_id": snippet.get("channelId", ""),
            "channel_title": snippet.get("channelTitle", ""),
            "published_at": snippet.get("publishedAt", ""),
            "duration_seconds": duration_seconds,
            "duration_formatted": self._format_duration(duration_seconds),
            "thumbnail_url": snippet.get("thumbnails", {}).get("maxres", {}).get("url", 
                           snippet.get("thumbnails", {}).get("high", {}).get("url", "")),
            "tags": tags,
            "category_id": snippet.get("categoryId", ""),
            "statistics": {
                "view_count": views,
                "like_count": likes,
                "dislike_count": int(stats.get("dislikeCount", 0)),
                "comment_count": comments,
                "engagement_rate": round(engagement_rate, 2)
            }
        }
    
    async def _process_channel_analytics(
        self,
        channel: Dict[str, Any],
        videos: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Process channel data into comprehensive analytics"""
        
        snippet = channel.get("snippet", {})
        stats = channel.get("statistics", {})
        
        # Calculate video performance metrics
        if videos:
            total_views = sum(video["statistics"]["view_count"] for video in videos)
            total_engagement = sum(
                video["statistics"]["like_count"] + video["statistics"]["comment_count"]
                for video in videos
            )
            avg_views = total_views / len(videos)
            avg_engagement_rate = sum(video["statistics"]["engagement_rate"] for video in videos) / len(videos)
            
            # Find top performing videos
            top_videos = sorted(videos, key=lambda x: x["statistics"]["view_count"], reverse=True)[:5]
        else:
            total_views = 0
            avg_views = 0
            avg_engagement_rate = 0
            top_videos = []
        
        return {
            "channel_id": channel["id"],
            "title": snippet.get("title", ""),
            "description": snippet.get("description", ""),
            "published_at": snippet.get("publishedAt", ""),
            "thumbnail_url": snippet.get("thumbnails", {}).get("high", {}).get("url", ""),
            "statistics": {
                "subscriber_count": int(stats.get("subscriberCount", 0)),
                "video_count": int(stats.get("videoCount", 0)),
                "total_view_count": int(stats.get("viewCount", 0))
            },
            "recent_performance": {
                "videos_analyzed": len(videos),
                "total_recent_views": total_views,
                "average_views_per_video": round(avg_views, 0),
                "average_engagement_rate": round(avg_engagement_rate, 2),
                "top_performing_videos": top_videos
            }
        }
    
    def _parse_duration(self, duration_iso: str) -> int:
        """Parse ISO 8601 duration to seconds"""
        if not duration_iso.startswith('PT'):
            return 0
        
        duration_iso = duration_iso[2:]  # Remove 'PT'
        
        hours = 0
        minutes = 0
        seconds = 0
        
        # Parse hours
        if 'H' in duration_iso:
            h_split = duration_iso.split('H')
            hours = int(h_split[0])
            duration_iso = h_split[1]
        
        # Parse minutes
        if 'M' in duration_iso:
            m_split = duration_iso.split('M')
            minutes = int(m_split[0])
            duration_iso = m_split[1]
        
        # Parse seconds
        if 'S' in duration_iso:
            seconds = int(duration_iso.split('S')[0])
        
        return hours * 3600 + minutes * 60 + seconds
    
    def _format_duration(self, seconds: int) -> str:
        """Format duration in seconds to HH:MM:SS or MM:SS"""
        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes:02d}:{seconds:02d}"
    
    async def _analyze_trending_patterns(self, videos: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in trending videos"""
        
        if not videos:
            return {"error": "No trending videos to analyze"}
        
        # Analyze title patterns
        title_lengths = [len(video["title"]) for video in videos]
        
        # Analyze tags
        all_tags = []
        for video in videos:
            all_tags.extend(video["tags"])
        
        # Count tag frequency
        tag_frequency = {}
        for tag in all_tags:
            tag_frequency[tag] = tag_frequency.get(tag, 0) + 1
        
        top_tags = sorted(tag_frequency.items(), key=lambda x: x[1], reverse=True)[:20]
        
        # Analyze upload timing
        upload_hours = []
        for video in videos:
            try:
                published_dt = datetime.fromisoformat(video["published_at"].replace('Z', '+00:00'))
                upload_hours.append(published_dt.hour)
            except:
                continue
        
        return {
            "total_trending_videos": len(videos),
            "title_analysis": {
                "average_title_length": round(sum(title_lengths) / len(title_lengths), 1),
                "title_length_range": f"{min(title_lengths)}-{max(title_lengths)} characters"
            },
            "top_trending_tags": [{"tag": tag, "frequency": freq} for tag, freq in top_tags],
            "upload_timing": {
                "most_common_hours": self._get_most_common_hours(upload_hours)
            },
            "performance_insights": self._extract_performance_insights(videos)
        }
    
    def _get_most_common_hours(self, hours: List[int]) -> List[Dict[str, Any]]:
        """Get most common upload hours"""
        if not hours:
            return []
        
        hour_frequency = {}
        for hour in hours:
            hour_frequency[hour] = hour_frequency.get(hour, 0) + 1
        
        sorted_hours = sorted(hour_frequency.items(), key=lambda x: x[1], reverse=True)
        return [{"hour": hour, "count": count} for hour, count in sorted_hours[:5]]
    
    def _extract_performance_insights(self, videos: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Extract performance insights from video data"""
        
        if not videos:
            return {}
        
        views = [video["statistics"]["view_count"] for video in videos]
        engagement_rates = [video["statistics"]["engagement_rate"] for video in videos]
        
        return {
            "average_views": round(sum(views) / len(views), 0),
            "view_range": f"{min(views):,} - {max(views):,}",
            "average_engagement_rate": round(sum(engagement_rates) / len(engagement_rates), 2),
            "high_performers": len([v for v in views if v > sum(views) / len(views) * 2])
        }
    
    async def _generate_keyword_variations(self, base_keyword: str) -> List[str]:
        """Generate keyword variations for opportunity analysis"""
        
        variations = [base_keyword]
        
        # Add question formats
        question_words = ["how to", "why", "what", "when", "where", "which"]
        for q_word in question_words:
            variations.append(f"{q_word} {base_keyword}")
        
        # Add modifier words
        modifiers = ["best", "top", "ultimate", "complete", "advanced", "beginner", "2025", "guide", "tutorial", "tips"]
        for modifier in modifiers:
            variations.append(f"{modifier} {base_keyword}")
            variations.append(f"{base_keyword} {modifier}")
        
        return variations
    
    async def _analyze_keyword_competition(self, keyword: str, videos: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze competition level for a keyword"""
        
        if not videos:
            return {
                "keyword": keyword,
                "competition_level": "low",
                "opportunity_score": 9,
                "average_views": 0,
                "top_competitor_views": 0
            }
        
        views = [video["statistics"]["view_count"] for video in videos]
        avg_views = sum(views) / len(views)
        max_views = max(views)
        
        # Determine competition level
        if avg_views > 1000000:  # 1M+ average views
            competition_level = "high"
            opportunity_score = 3
        elif avg_views > 100000:  # 100K+ average views
            competition_level = "medium"
            opportunity_score = 6
        else:
            competition_level = "low"
            opportunity_score = 9
        
        return {
            "keyword": keyword,
            "competition_level": competition_level,
            "opportunity_score": opportunity_score,
            "average_views": round(avg_views, 0),
            "top_competitor_views": max_views,
            "total_results": len(videos)
        }
    
    # SEO Analysis Methods
    
    async def _analyze_title_seo(self, title: str) -> float:
        """Analyze title SEO effectiveness"""
        score = 0.0
        
        # Length check (50-60 characters optimal)
        if 50 <= len(title) <= 60:
            score += 2.5
        elif 40 <= len(title) <= 70:
            score += 2.0
        else:
            score += 1.0
        
        # Keyword placement (beginning is better)
        # Number/question words
        if any(word in title.lower() for word in ['how to', 'why', 'what', 'best', 'top']):
            score += 2.0
        
        # Numbers in title
        if any(char.isdigit() for char in title):
            score += 1.5
        
        # Capitalization
        if title[0].isupper():
            score += 1.0
        
        # Emotional words
        emotional_words = ['amazing', 'incredible', 'secret', 'ultimate', 'shocking']
        if any(word in title.lower() for word in emotional_words):
            score += 2.0
        
        return min(score, 10.0)
    
    async def _analyze_description_seo(self, description: str) -> float:
        """Analyze description SEO effectiveness"""
        score = 0.0
        
        # Length check (125+ characters)
        if len(description) >= 125:
            score += 3.0
        else:
            score += 1.0
        
        # Keywords in first 125 characters
        first_part = description[:125].lower()
        keyword_density = len([word for word in first_part.split() if len(word) > 3]) / max(len(first_part.split()), 1)
        score += min(keyword_density * 5, 3.0)
        
        # Links and CTAs
        if 'http' in description:
            score += 1.0
        
        if any(cta in description.lower() for cta in ['subscribe', 'like', 'comment', 'share']):
            score += 1.0
        
        # Timestamps
        if re.search(r'\d{1,2}:\d{2}', description):
            score += 2.0
        
        return min(score, 10.0)
    
    async def _analyze_tags_seo(self, tags: List[str]) -> float:
        """Analyze tags SEO effectiveness"""
        if not tags:
            return 2.0
        
        score = 0.0
        
        # Tag count (5-15 optimal)
        if 5 <= len(tags) <= 15:
            score += 3.0
        else:
            score += 2.0
        
        # Tag length variety
        tag_lengths = [len(tag) for tag in tags]
        if min(tag_lengths) >= 3 and max(tag_lengths) <= 20:
            score += 2.0
        
        # Long-tail keywords
        long_tail_count = len([tag for tag in tags if len(tag.split()) > 2])
        score += min(long_tail_count / len(tags) * 3, 3.0)
        
        # Specific vs generic
        specific_score = len([tag for tag in tags if len(tag) > 10]) / len(tags)
        score += specific_score * 2
        
        return min(score, 10.0)
    
    async def _analyze_thumbnail_seo(self, thumbnail_url: str) -> float:
        """Analyze thumbnail SEO potential (basic assessment)"""
        # Since we can't analyze the actual image without computer vision,
        # we'll return a base score and enhance this later
        return 7.0  # Neutral score - will be enhanced with thumbnail analysis
    
    async def _calculate_engagement_score(self, stats: Dict[str, Any]) -> float:
        """Calculate engagement score based on statistics"""
        views = stats.get("view_count", 0)
        likes = stats.get("like_count", 0)
        comments = stats.get("comment_count", 0)
        
        if views == 0:
            return 0.0
        
        engagement_rate = ((likes + comments) / views) * 100
        
        # Score based on engagement rate
        if engagement_rate >= 5.0:
            return 10.0
        elif engagement_rate >= 3.0:
            return 8.0
        elif engagement_rate >= 2.0:
            return 6.0
        elif engagement_rate >= 1.0:
            return 4.0
        else:
            return 2.0
    
    def _get_seo_grade(self, score: float) -> str:
        """Convert SEO score to letter grade"""
        if score >= 9.0:
            return "A+"
        elif score >= 8.0:
            return "A"
        elif score >= 7.0:
            return "B+"
        elif score >= 6.0:
            return "B"
        elif score >= 5.0:
            return "C+"
        elif score >= 4.0:
            return "C"
        else:
            return "D"
    
    async def _generate_seo_suggestions(
        self,
        seo_analysis: Dict[str, Any],
        video: Dict[str, Any]
    ) -> List[str]:
        """Generate specific SEO improvement suggestions"""
        
        suggestions = []
        
        # Title suggestions
        if seo_analysis["title_score"] < 7.0:
            if len(video["title"]) < 50:
                suggestions.append("Consider expanding your title to 50-60 characters for better SEO")
            if not any(char.isdigit() for char in video["title"]):
                suggestions.append("Add numbers to your title to increase click-through rate")
        
        # Description suggestions
        if seo_analysis["description_score"] < 7.0:
            if len(video["description"]) < 125:
                suggestions.append("Expand your description to at least 125 characters")
            if 'http' not in video["description"]:
                suggestions.append("Add relevant links to your description")
        
        # Tags suggestions
        if seo_analysis["tags_score"] < 7.0:
            if len(video["tags"]) < 5:
                suggestions.append("Add more tags (aim for 5-15 relevant tags)")
            suggestions.append("Include more long-tail keyword tags")
        
        # Engagement suggestions
        if seo_analysis["engagement_score"] < 7.0:
            suggestions.append("Encourage more likes and comments to boost engagement")
            suggestions.append("Add call-to-actions in your video and description")
        
        return suggestions
    
    async def _analyze_competitor_patterns(self, competitors: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns across competitor channels"""
        
        if not competitors:
            return {"error": "No competitor data to analyze"}
        
        # Aggregate competitor metrics
        total_subscribers = sum(comp["statistics"]["subscriber_count"] for comp in competitors)
        avg_subscribers = total_subscribers / len(competitors)
        
        # Analyze top performing content
        all_top_videos = []
        for comp in competitors:
            all_top_videos.extend(comp["recent_performance"]["top_performing_videos"])
        
        # Content themes analysis
        all_titles = [video["title"] for video in all_top_videos]
        common_words = self._extract_common_words(all_titles)
        
        return {
            "competitors_analyzed": len(competitors),
            "market_insights": {
                "average_subscribers": round(avg_subscribers, 0),
                "total_market_subscribers": total_subscribers,
                "common_content_themes": common_words,
                "average_engagement_rate": round(
                    sum(comp["recent_performance"]["average_engagement_rate"] for comp in competitors) / len(competitors), 2
                )
            },
            "opportunities": self._identify_content_gaps(competitors),
            "best_practices": self._extract_best_practices(competitors)
        }
    
    def _extract_common_words(self, titles: List[str]) -> List[Dict[str, Any]]:
        """Extract common words from titles"""
        word_freq = {}
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must'}
        
        for title in titles:
            words = title.lower().split()
            for word in words:
                clean_word = re.sub(r'[^\w]', '', word)
                if len(clean_word) > 3 and clean_word not in stop_words:
                    word_freq[clean_word] = word_freq.get(clean_word, 0) + 1
        
        return [{"word": word, "frequency": freq} for word, freq in sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:15]]
    
    def _identify_content_gaps(self, competitors: List[Dict[str, Any]]) -> List[str]:
        """Identify content gaps and opportunities"""
        return [
            "Consider creating content in underserved niches",
            "Focus on trending topics your competitors haven't covered",
            "Experiment with different content formats (shorts, long-form, etc.)",
            "Target keywords with lower competition but good search volume"
        ]
    
    def _extract_best_practices(self, competitors: List[Dict[str, Any]]) -> List[str]:
        """Extract best practices from top competitors"""
        return [
            "Maintain consistent upload schedule",
            "Optimize titles for both SEO and click-through rate",
            "Use engaging thumbnails with high contrast",
            "Include strong calls-to-action in videos and descriptions",
            "Engage with audience through comments and community posts"
        ]

# Initialize global YouTube Data API service
youtube_data_api = YouTubeDataAPI()