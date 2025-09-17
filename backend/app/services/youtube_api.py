"""
VidGenius AI - YouTube Data API v3 Integration
Real-time video data fetching and analysis
"""

import asyncio
import httpx
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
import json
from app.core.config import settings

class YouTubeAPIService:
    """YouTube Data API v3 service for fetching real video data"""
    
    def __init__(self):
        self.api_key = settings.YOUTUBE_API_KEY
        self.base_url = "https://www.googleapis.com/youtube/v3"
        
    async def fetch_channel_videos(
        self, 
        channel_id: str, 
        max_results: int = 50
    ) -> Dict[str, Any]:
        """Fetch videos from a YouTube channel"""
        
        try:
            async with httpx.AsyncClient() as client:
                # First get channel details
                channel_response = await client.get(
                    f"{self.base_url}/channels",
                    params={
                        "key": self.api_key,
                        "id": channel_id,
                        "part": "snippet,statistics,contentDetails"
                    }
                )
                
                if channel_response.status_code != 200:
                    return {"error": "Channel not found"}
                
                channel_data = channel_response.json()
                
                # Get uploads playlist ID
                uploads_playlist_id = channel_data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
                
                # Fetch videos from uploads playlist
                videos_response = await client.get(
                    f"{self.base_url}/playlistItems",
                    params={
                        "key": self.api_key,
                        "playlistId": uploads_playlist_id,
                        "part": "snippet,contentDetails",
                        "maxResults": max_results
                    }
                )
                
                if videos_response.status_code != 200:
                    return {"error": "Failed to fetch videos"}
                
                videos_data = videos_response.json()
                video_ids = [item["contentDetails"]["videoId"] for item in videos_data["items"]]
                
                # Get detailed video statistics
                video_stats = await self.fetch_video_statistics(video_ids)
                
                # Combine data
                enriched_videos = []
                for video_item, stats in zip(videos_data["items"], video_stats):
                    enriched_video = {
                        "id": video_item["contentDetails"]["videoId"],
                        "title": video_item["snippet"]["title"],
                        "description": video_item["snippet"]["description"],
                        "thumbnail": video_item["snippet"]["thumbnails"]["medium"]["url"],
                        "publishedAt": video_item["snippet"]["publishedAt"],
                        "tags": video_item["snippet"].get("tags", []),
                        "statistics": stats,
                        "duration": await self.get_video_duration(video_item["contentDetails"]["videoId"]),
                        "viq_score": self.calculate_viq_score(stats, video_item["snippet"])
                    }
                    enriched_videos.append(enriched_video)
                
                return {
                    "channel": channel_data["items"][0],
                    "videos": enriched_videos,
                    "total_videos": len(enriched_videos)
                }
                
        except Exception as e:
            return {"error": f"YouTube API error: {str(e)}"}
    
    async def fetch_video_statistics(self, video_ids: List[str]) -> List[Dict[str, Any]]:
        """Fetch detailed statistics for multiple videos"""
        
        try:
            async with httpx.AsyncClient() as client:
                # YouTube API allows max 50 video IDs per request
                chunks = [video_ids[i:i+50] for i in range(0, len(video_ids), 50)]
                all_stats = []
                
                for chunk in chunks:
                    response = await client.get(
                        f"{self.base_url}/videos",
                        params={
                            "key": self.api_key,
                            "id": ",".join(chunk),
                            "part": "statistics,contentDetails,snippet"
                        }
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        for item in data["items"]:
                            stats = item["statistics"]
                            all_stats.append({
                                "viewCount": int(stats.get("viewCount", 0)),
                                "likeCount": int(stats.get("likeCount", 0)),
                                "commentCount": int(stats.get("commentCount", 0)),
                                "duration": item["contentDetails"]["duration"],
                                "definition": item["contentDetails"]["definition"]
                            })
                
                return all_stats
                
        except Exception as e:
            return [{"viewCount": 0, "likeCount": 0, "commentCount": 0} for _ in video_ids]
    
    async def search_videos(
        self,
        query: str,
        max_results: int = 50,
        order: str = "relevance"
    ) -> Dict[str, Any]:
        """Search for videos by query"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/search",
                    params={
                        "key": self.api_key,
                        "q": query,
                        "part": "snippet",
                        "maxResults": max_results,
                        "order": order,
                        "type": "video"
                    }
                )
                
                if response.status_code == 200:
                    search_data = response.json()
                    video_ids = [item["id"]["videoId"] for item in search_data["items"]]
                    video_stats = await self.fetch_video_statistics(video_ids)
                    
                    enriched_results = []
                    for search_item, stats in zip(search_data["items"], video_stats):
                        enriched_result = {
                            "id": search_item["id"]["videoId"],
                            "title": search_item["snippet"]["title"],
                            "description": search_item["snippet"]["description"],
                            "thumbnail": search_item["snippet"]["thumbnails"]["medium"]["url"],
                            "channelTitle": search_item["snippet"]["channelTitle"],
                            "publishedAt": search_item["snippet"]["publishedAt"],
                            "statistics": stats,
                            "viq_score": self.calculate_viq_score(stats, search_item["snippet"])
                        }
                        enriched_results.append(enriched_result)
                    
                    return {
                        "query": query,
                        "videos": enriched_results,
                        "total_results": len(enriched_results)
                    }
                else:
                    return {"error": "Search failed"}
                    
        except Exception as e:
            return {"error": f"Search error: {str(e)}"}
    
    async def get_trending_videos(
        self,
        region_code: str = "IN",
        category_id: str = "10",  # Music category
        max_results: int = 50
    ) -> Dict[str, Any]:
        """Get trending videos in specific region and category"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/videos",
                    params={
                        "key": self.api_key,
                        "part": "snippet,statistics",
                        "chart": "mostPopular",
                        "regionCode": region_code,
                        "videoCategoryId": category_id,
                        "maxResults": max_results
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    trending_videos = []
                    
                    for item in data["items"]:
                        video = {
                            "id": item["id"],
                            "title": item["snippet"]["title"],
                            "description": item["snippet"]["description"],
                            "thumbnail": item["snippet"]["thumbnails"]["medium"]["url"],
                            "channelTitle": item["snippet"]["channelTitle"],
                            "publishedAt": item["snippet"]["publishedAt"],
                            "statistics": {
                                "viewCount": int(item["statistics"].get("viewCount", 0)),
                                "likeCount": int(item["statistics"].get("likeCount", 0)),
                                "commentCount": int(item["statistics"].get("commentCount", 0))
                            },
                            "viq_score": self.calculate_viq_score(
                                item["statistics"], item["snippet"]
                            )
                        }
                        trending_videos.append(video)
                    
                    return {
                        "trending_videos": trending_videos,
                        "region": region_code,
                        "category": category_id
                    }
                else:
                    return {"error": "Failed to fetch trending videos"}
                    
        except Exception as e:
            return {"error": f"Trending videos error: {str(e)}"}
    
    async def get_video_analytics(self, video_id: str) -> Dict[str, Any]:
        """Get detailed analytics for a specific video"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/videos",
                    params={
                        "key": self.api_key,
                        "id": video_id,
                        "part": "snippet,statistics,contentDetails,status,topicDetails"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data["items"]:
                        video = data["items"][0]
                        
                        analytics = {
                            "basic_info": {
                                "title": video["snippet"]["title"],
                                "description": video["snippet"]["description"],
                                "publishedAt": video["snippet"]["publishedAt"],
                                "tags": video["snippet"].get("tags", []),
                                "categoryId": video["snippet"]["categoryId"]
                            },
                            "performance": {
                                "viewCount": int(video["statistics"].get("viewCount", 0)),
                                "likeCount": int(video["statistics"].get("likeCount", 0)),
                                "commentCount": int(video["statistics"].get("commentCount", 0)),
                                "duration": video["contentDetails"]["duration"]
                            },
                            "seo_analysis": self.analyze_video_seo(video),
                            "optimization_suggestions": self.generate_optimization_suggestions(video)
                        }
                        
                        return analytics
                else:
                    return {"error": "Video not found"}
                    
        except Exception as e:
            return {"error": f"Analytics error: {str(e)}"}
    
    def calculate_viq_score(self, statistics: Dict[str, Any], snippet: Dict[str, Any]) -> int:
        """Calculate VidIQ-style score based on multiple factors"""
        
        view_count = int(statistics.get("viewCount", 0))
        like_count = int(statistics.get("likeCount", 0))
        comment_count = int(statistics.get("commentCount", 0))
        
        # Title optimization score
        title = snippet.get("title", "")
        title_score = min(len(title.split()), 10) * 5  # Max 50 points
        
        # Engagement score
        if view_count > 0:
            like_ratio = (like_count / view_count) * 100
            comment_ratio = (comment_count / view_count) * 100
            engagement_score = min(like_ratio * 10 + comment_ratio * 5, 30)  # Max 30 points
        else:
            engagement_score = 0
        
        # Tags score
        tags = snippet.get("tags", [])
        tags_score = min(len(tags), 10) * 2  # Max 20 points
        
        # Base score calculation
        base_score = title_score + engagement_score + tags_score
        
        return min(int(base_score), 100)
    
    def analyze_video_seo(self, video: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze SEO aspects of a video"""
        
        snippet = video["snippet"]
        statistics = video["statistics"]
        
        return {
            "title_analysis": {
                "length": len(snippet["title"]),
                "word_count": len(snippet["title"].split()),
                "optimal_length": 50 <= len(snippet["title"]) <= 60,
                "contains_numbers": any(char.isdigit() for char in snippet["title"])
            },
            "description_analysis": {
                "length": len(snippet.get("description", "")),
                "optimal_length": len(snippet.get("description", "")) >= 125,
                "has_links": "http" in snippet.get("description", "").lower()
            },
            "tags_analysis": {
                "count": len(snippet.get("tags", [])),
                "optimal_count": 5 <= len(snippet.get("tags", [])) <= 15,
                "tags": snippet.get("tags", [])
            },
            "engagement_metrics": {
                "view_count": int(statistics.get("viewCount", 0)),
                "like_count": int(statistics.get("likeCount", 0)),
                "comment_count": int(statistics.get("commentCount", 0)),
                "engagement_rate": self.calculate_engagement_rate(statistics)
            }
        }
    
    def generate_optimization_suggestions(self, video: Dict[str, Any]) -> List[Dict[str, str]]:
        """Generate optimization suggestions for a video"""
        
        suggestions = []
        snippet = video["snippet"]
        statistics = video["statistics"]
        
        # Title suggestions
        if len(snippet["title"]) < 50:
            suggestions.append({
                "type": "title",
                "priority": "high",
                "suggestion": "Expand your title to 50-60 characters for better SEO",
                "current_length": str(len(snippet["title"]))
            })
        
        # Description suggestions
        if len(snippet.get("description", "")) < 125:
            suggestions.append({
                "type": "description",
                "priority": "high",
                "suggestion": "Add more detailed description (minimum 125 characters)",
                "current_length": str(len(snippet.get("description", "")))
            })
        
        # Tags suggestions
        tag_count = len(snippet.get("tags", []))
        if tag_count < 5:
            suggestions.append({
                "type": "tags",
                "priority": "medium",
                "suggestion": f"Add more tags (currently {tag_count}, recommended 5-15)",
                "current_count": str(tag_count)
            })
        
        # Engagement suggestions
        view_count = int(statistics.get("viewCount", 0))
        like_count = int(statistics.get("likeCount", 0))
        
        if view_count > 0 and (like_count / view_count) < 0.01:
            suggestions.append({
                "type": "engagement",
                "priority": "medium",
                "suggestion": "Low like ratio - consider adding call-to-action in description",
                "like_ratio": f"{(like_count / view_count) * 100:.2f}%"
            })
        
        return suggestions
    
    def calculate_engagement_rate(self, statistics: Dict[str, Any]) -> float:
        """Calculate engagement rate"""
        
        view_count = int(statistics.get("viewCount", 0))
        like_count = int(statistics.get("likeCount", 0))
        comment_count = int(statistics.get("commentCount", 0))
        
        if view_count == 0:
            return 0.0
        
        engagement = (like_count + comment_count) / view_count * 100
        return round(engagement, 2)
    
    async def get_video_duration(self, video_id: str) -> str:
        """Get formatted video duration"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/videos",
                    params={
                        "key": self.api_key,
                        "id": video_id,
                        "part": "contentDetails"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data["items"]:
                        duration = data["items"][0]["contentDetails"]["duration"]
                        return self.parse_duration(duration)
                
                return "0:00"
                
        except Exception:
            return "0:00"
    
    def parse_duration(self, duration: str) -> str:
        """Parse ISO 8601 duration to readable format"""
        
        # Remove PT prefix
        duration = duration[2:]
        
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
        
        if hours > 0:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes}:{seconds:02d}"


# Create service instance
youtube_service = YouTubeAPIService()