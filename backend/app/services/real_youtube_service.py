"""
Real YouTube Analytics API Integration
Fetches actual data from YouTube Studio and YouTube Data API v3
"""

import os
import json
import asyncio
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.oauth2.service_account import Credentials
import logging

logger = logging.getLogger(__name__)

class RealYouTubeService:
    """Real YouTube Data and Analytics API integration with OAuth2 support"""

    def __init__(self):
        self.api_key = os.getenv('YOUTUBE_API_KEY')
        self.youtube = None
        self.youtube_analytics = None
        self.initialized = False
        self.oauth_tokens = {}  # Store user tokens

        try:
            self._initialize_service()
        except Exception as e:
            logger.error(f"YouTube service initialization failed: {e}")
            self.initialized = False

    def _initialize_service(self):
        """Initialize YouTube services with proper error handling"""
        if not self.api_key or self.api_key == "your_youtube_api_key_here":
            logger.warning("YouTube API key not configured properly")
            return

        try:
            # Initialize YouTube Data API v3
            self.youtube = build(
                'youtube',
                'v3',
                developerKey=self.api_key,
                cache_discovery=False
            )

            # Test the connection
            test_response = self.youtube.channels().list(
                part='snippet',
                id='UC_x5XG1OV2P6uZZ5FSM9Ttw'  # Google Developers channel for testing
            ).execute()

            if test_response.get('items'):
                self.initialized = True
                logger.info("✅ YouTube API service initialized successfully")
            else:
                logger.warning("YouTube API test failed - no response")

        except HttpError as e:
            logger.error(f"YouTube API HTTP error: {e}")
            if "quotaExceeded" in str(e):
                logger.error("YouTube API quota exceeded")
        except Exception as e:
            logger.error(f"YouTube API initialization error: {e}")

    def is_available(self) -> bool:
        """Check if YouTube API service is available"""
        return self.initialized and self.youtube is not None

    def set_user_token(self, user_id: str, access_token: str):
        """Store user's OAuth access token"""
        self.oauth_tokens[user_id] = access_token

    def get_user_token(self, user_id: str) -> str:
        """Get user's OAuth access token"""
        return self.oauth_tokens.get(user_id)

    def has_user_authorization(self, user_id: str) -> bool:
        """Check if user has provided OAuth authorization"""
        return user_id in self.oauth_tokens

    async def get_real_channel_data(self, channel_id: str) -> Dict[str, Any]:
        """Get real channel data from YouTube API"""
        if not self.is_available():
            return self._get_fallback_channel_data(channel_id)

        try:
            # Get channel details
            channel_response = self.youtube.channels().list(
                part='snippet,statistics,brandingSettings',
                id=channel_id
            ).execute()

            if not channel_response.get('items'):
                return self._get_fallback_channel_data(channel_id)

            channel = channel_response['items'][0]
            snippet = channel['snippet']
            stats = channel['statistics']

            return {
                'id': channel_id,
                'title': snippet['title'],
                'description': snippet.get('description', ''),
                'subscribers': int(stats.get('subscriberCount', 0)),
                'total_videos': int(stats.get('videoCount', 0)),
                'total_views': int(stats.get('viewCount', 0)),
                'thumbnail': snippet.get('thumbnails', {}).get('high', {}).get('url', ''),
                'handle': snippet.get('customUrl', ''),
                'country': snippet.get('country', ''),
                'language': snippet.get('defaultLanguage', 'en'),
                'created_date': snippet['publishedAt'][:10],
                'data_source': 'youtube_api'
            }

        except HttpError as e:
            logger.error(f"YouTube API error getting channel data: {e}")
            return self._get_fallback_channel_data(channel_id)
        except Exception as e:
            logger.error(f"Error getting channel data: {e}")
            return self._get_fallback_channel_data(channel_id)

    async def get_real_channel_videos(self, channel_id: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """Get real videos from YouTube API"""
        if not self.is_available():
            return self._get_fallback_videos_data()

        try:
            # Get uploads playlist ID
            channel_response = self.youtube.channels().list(
                part='contentDetails',
                id=channel_id
            ).execute()

            if not channel_response.get('items'):
                return self._get_fallback_videos_data()

            uploads_playlist_id = channel_response['items'][0]['contentDetails']['relatedPlaylists']['uploads']

            # Get videos from uploads playlist
            videos_response = self.youtube.playlistItems().list(
                part='snippet',
                playlistId=uploads_playlist_id,
                maxResults=min(max_results, 50)
            ).execute()

            video_ids = [item['snippet']['resourceId']['videoId'] for item in videos_response.get('items', [])]

            if not video_ids:
                return self._get_fallback_videos_data()

            # Get detailed video information
            videos_details = self.youtube.videos().list(
                part='snippet,statistics,contentDetails',
                id=','.join(video_ids)
            ).execute()

            videos = []
            for item in videos_details.get('items', []):
                snippet = item['snippet']
                stats = item['statistics']
                content_details = item['contentDetails']

                # Parse duration
                duration = self._parse_duration(content_details.get('duration', 'PT0S'))

                # Calculate publish date
                published_at = datetime.fromisoformat(snippet['publishedAt'].replace('Z', '+00:00'))
                days_ago = (datetime.now().replace(tzinfo=published_at.tzinfo) - published_at).days

                if days_ago == 0:
                    publish_date = "Today"
                elif days_ago == 1:
                    publish_date = "1 day ago"
                elif days_ago < 7:
                    publish_date = f"{days_ago} days ago"
                elif days_ago < 30:
                    weeks = days_ago // 7
                    publish_date = f"{weeks} week{'s' if weeks > 1 else ''} ago"
                else:
                    months = days_ago // 30
                    publish_date = f"{months} month{'s' if months > 1 else ''} ago"

                videos.append({
                    'id': item['id'],
                    'title': snippet['title'],
                    'description': snippet['description'][:200] + '...' if len(snippet['description']) > 200 else snippet['description'],
                    'views': self._format_number(int(stats.get('viewCount', 0))),
                    'likes': int(stats.get('likeCount', 0)),
                    'comments': int(stats.get('commentCount', 0)),
                    'duration': duration,
                    'published_at': snippet['publishedAt'],
                    'publishDate': publish_date,
                    'thumbnail': snippet.get('thumbnails', {}).get('maxresdefault', {}).get('url', snippet.get('thumbnails', {}).get('high', {}).get('url', '')),
                    'status': 'optimized' if int(stats.get('viewCount', 0)) > 10000 else 'needs-optimization',
                    'data_source': 'youtube_api'
                })

            return videos

        except HttpError as e:
            logger.error(f"YouTube API error getting videos: {e}")
            return self._get_fallback_videos_data()
        except Exception as e:
            logger.error(f"Error getting videos: {e}")
            return self._get_fallback_videos_data()

    async def get_real_analytics(self, channel_id: str, user_id: str = None) -> Dict[str, Any]:
        """Get real analytics data - uses OAuth if available, otherwise public data"""

        # If user has authorized OAuth, get YouTube Studio analytics
        if user_id and self.has_user_authorization(user_id):
            return await self._get_youtube_studio_analytics(channel_id, user_id)

        # Otherwise fall back to public API data
        if not self.is_available():
            return self._get_fallback_analytics_data()

        try:
            # Get current stats
            current_stats = await self.get_real_channel_data(channel_id)
            if not current_stats:
                return self._get_fallback_analytics_data()

            # Get recent videos for engagement analysis
            videos = await self.get_real_channel_videos(channel_id, 10)

            # Calculate average engagement
            total_views = sum(self._parse_views(video['views']) for video in videos)
            total_likes = sum(video['likes'] for video in videos)
            total_comments = sum(video['comments'] for video in videos)

            avg_views = total_views / len(videos) if videos else 0
            avg_likes = total_likes / len(videos) if videos else 0
            avg_comments = total_comments / len(videos) if videos else 0

            # Calculate engagement rate
            engagement_rate = ((total_likes + total_comments) / total_views * 100) if total_views > 0 else 0

            return {
                'total_views': current_stats['total_views'],
                'subscribers': current_stats['subscribers'],
                'total_videos': current_stats['total_videos'],
                'avg_views_per_video': int(avg_views),
                'avg_likes_per_video': int(avg_likes),
                'avg_comments_per_video': int(avg_comments),
                'engagement_rate': round(engagement_rate, 2),
                'estimated_watch_time_hours': int(current_stats['total_views'] * 0.65 / 3600),
                'performance_score': self._calculate_performance_score(current_stats, engagement_rate),
                'data_source': 'youtube_api_public',
                'last_updated': datetime.now().isoformat(),
                'authorization_required': True,
                'message': 'For detailed analytics, please authorize YouTube Studio access'
            }

        except Exception as e:
            logger.error(f"Analytics error: {e}")
            return self._get_fallback_analytics_data()

    async def _get_youtube_studio_analytics(self, channel_id: str, user_id: str) -> Dict[str, Any]:
        """Get YouTube Studio analytics using OAuth token"""
        try:
            from app.services.youtube_oauth import youtube_oauth

            access_token = self.get_user_token(user_id)
            if not access_token:
                return self._get_fallback_analytics_data()

            # Get last 30 days analytics
            end_date = datetime.now().strftime('%Y-%m-%d')
            start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')

            analytics_result = await youtube_oauth.get_channel_analytics(
                access_token, channel_id, start_date, end_date
            )

            if analytics_result.get('success'):
                analytics_data = analytics_result['analytics']
                summary = analytics_data.get('summary', {})

                return {
                    'total_views': summary.get('total_views', 0),
                    'subscribers': summary.get('total_subscribersGained', 0),
                    'total_videos': 0,  # This requires separate API call
                    'avg_views_per_video': summary.get('average_views', 0),
                    'avg_likes_per_video': summary.get('average_likes', 0),
                    'avg_comments_per_video': summary.get('average_comments', 0),
                    'engagement_rate': self._calculate_engagement_rate(summary),
                    'estimated_watch_time_hours': summary.get('total_estimatedMinutesWatched', 0) // 60,
                    'performance_score': self._calculate_studio_performance_score(summary),
                    'data_source': 'youtube_studio',
                    'date_range': f'{start_date} to {end_date}',
                    'last_updated': datetime.now().isoformat(),
                    'detailed_analytics': analytics_data
                }
            else:
                logger.error(f"YouTube Studio analytics error: {analytics_result.get('error')}")
                return self._get_fallback_analytics_data()

        except Exception as e:
            logger.error(f"YouTube Studio analytics error: {e}")
            return self._get_fallback_analytics_data()

    def _parse_duration(self, duration_str: str) -> str:
        """Parse ISO 8601 duration to MM:SS format"""
        import re
        match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration_str)
        if not match:
            return "0:00"

        hours, minutes, seconds = match.groups()
        hours = int(hours) if hours else 0
        minutes = int(minutes) if minutes else 0
        seconds = int(seconds) if seconds else 0

        total_minutes = hours * 60 + minutes
        return f"{total_minutes}:{seconds:02d}"

    def _format_number(self, num: int) -> str:
        """Format number for display (1000 -> 1K, 1000000 -> 1M)"""
        if num >= 1000000:
            return f"{num / 1000000:.1f}M"
        elif num >= 1000:
            return f"{num / 1000:.0f}K"
        else:
            return str(num)

    def _parse_views(self, views_str: str) -> int:
        """Parse view string back to integer"""
        if 'M' in views_str:
            return int(float(views_str.replace('M', '')) * 1000000)
        elif 'K' in views_str:
            return int(float(views_str.replace('K', '')) * 1000)
        else:
            return int(views_str.replace(',', ''))

    def _calculate_performance_score(self, stats: Dict, engagement_rate: float) -> int:
        """Calculate overall performance score (0-100)"""
        subscriber_score = min(stats['subscribers'] / 100000 * 30, 30)
        video_count_score = min(stats['total_videos'] / 1000 * 20, 20)
        engagement_score = min(engagement_rate * 5, 30)
        view_score = min(stats['total_views'] / 10000000 * 20, 20)

        total_score = subscriber_score + video_count_score + engagement_score + view_score
        return int(min(total_score, 100))

    def _calculate_engagement_rate(self, summary: Dict) -> float:
        """Calculate engagement rate from YouTube Studio analytics"""
        total_views = summary.get('total_views', 0)
        total_likes = summary.get('total_likes', 0)
        total_comments = summary.get('total_comments', 0)

        if total_views > 0:
            return round((total_likes + total_comments) / total_views * 100, 2)
        return 0.0

    def _calculate_studio_performance_score(self, summary: Dict) -> int:
        """Calculate performance score from YouTube Studio analytics"""
        views = summary.get('total_views', 0)
        subscribers = summary.get('total_subscribersGained', 0)
        engagement = self._calculate_engagement_rate(summary)
        watch_time = summary.get('total_estimatedMinutesWatched', 0)

        view_score = min(views / 100000 * 25, 25)
        subscriber_score = min(subscribers / 1000 * 25, 25)
        engagement_score = min(engagement * 5, 30)
        watch_time_score = min(watch_time / 100000 * 20, 20)

        total_score = view_score + subscriber_score + engagement_score + watch_time_score
        return int(min(total_score, 100))

    def _get_fallback_channel_data(self, channel_id: str) -> Dict[str, Any]:
        """Fallback demo data when YouTube API is not available"""
        return {
            'id': channel_id,
            'title': 'Demo Channel',
            'description': 'Demo channel description for development',
            'subscribers': 762000,
            'total_videos': 750,
            'total_views': 85000000,
            'thumbnail': 'https://yt3.googleusercontent.com/ytc/AIdro_nQW5_eKULXuT7CKXRaDRwbClqKlP4WN0eBBMNaQtw-ew=s800-c-k-c0x00ffffff-no-rj',
            'handle': '@demochannel',
            'country': 'US',
            'language': 'en',
            'created_date': '2020-01-01',
            'data_source': 'demo'
        }

    def _get_fallback_videos_data(self) -> List[Dict[str, Any]]:
        """Fallback demo videos when YouTube API is not available"""
        return [
            {
                'id': 'demo_video_1',
                'title': 'Demo Video - Educational Content for Kids',
                'description': 'This is a demo video showing educational content...',
                'views': '125K',
                'likes': 2543,
                'comments': 87,
                'duration': '12:45',
                'published_at': '2024-01-15T10:30:00Z',
                'publishDate': '2 days ago',
                'thumbnail': 'https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg',
                'status': 'optimized',
                'data_source': 'demo'
            },
            {
                'id': 'demo_video_2',
                'title': 'Demo Video - Learning Through Play',
                'description': 'Another demo video for development purposes...',
                'views': '850K',
                'likes': 15640,
                'comments': 456,
                'duration': '15:32',
                'published_at': '2024-01-12T14:15:00Z',
                'publishDate': '5 days ago',
                'thumbnail': 'https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg',
                'status': 'needs-optimization',
                'data_source': 'demo'
            }
        ]

    def _get_fallback_analytics_data(self) -> Dict[str, Any]:
        """Fallback analytics data when YouTube API is not available"""
        return {
            'total_views': 85000000,
            'subscribers': 762000,
            'total_videos': 750,
            'avg_views_per_video': 113333,
            'avg_likes_per_video': 3567,
            'avg_comments_per_video': 156,
            'engagement_rate': 3.2,
            'estimated_watch_time_hours': 15312,
            'performance_score': 87,
            'data_source': 'demo',
            'last_updated': datetime.now().isoformat()
        }

# Global instance
real_youtube_service = RealYouTubeService()