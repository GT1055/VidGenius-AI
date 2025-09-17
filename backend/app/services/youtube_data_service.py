"""
Real YouTube Data API v3 Service
Connects to actual YouTube API to fetch real channel data, videos, analytics
"""

import os
import re
import json
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import googleapiclient.discovery
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.errors import HttpError

class YouTubeDataService:
    """Real YouTube Data API v3 integration"""

    def __init__(self):
        self.api_key = os.getenv('YOUTUBE_API_KEY')
        self.youtube = None
        try:
            self._initialize_service()
        except Exception as e:
            print(f"⚠️ YouTube service initialization error: {e}")
            print("🔧 Running in demo mode")
            self.youtube = None

    def _initialize_service(self):
        """Initialize YouTube service with error handling"""
        try:
            if self.api_key:
                # Use only API key, no credentials to avoid auth errors
                self.youtube = googleapiclient.discovery.build(
                    'youtube', 'v3',
                    developerKey=self.api_key,
                    cache_discovery=False  # Avoid cache issues
                )
                print("✅ YouTube API service initialized successfully")
            else:
                print("⚠️ YouTube API key not found - running in demo mode")
                self.youtube = None
        except Exception as e:
            print(f"⚠️ YouTube API initialization failed: {e}")
            print("🔧 Falling back to demo mode")
            self.youtube = None

    def is_available(self) -> bool:
        """Check if YouTube API service is available"""
        return self.youtube is not None

    def search_channel_by_handle(self, handle: str) -> Optional[Dict]:
        """Search for channel by handle like @catrackkidstv"""
        if not self.is_available():
            return None

        try:
            # Remove @ if present
            handle = handle.replace('@', '')

            # Search for channels
            search_response = self.youtube.search().list(
                q=handle,
                type='channel',
                part='snippet',
                maxResults=50
            ).execute()

            for item in search_response.get('items', []):
                snippet = item['snippet']
                if handle.lower() in snippet.get('title', '').lower():
                    return {
                        'id': item['snippet']['channelId'],
                        'title': snippet['title'],
                        'description': snippet['description'],
                        'thumbnail': snippet.get('thumbnails', {}).get('high', {}).get('url', ''),
                        'published_at': snippet['publishedAt']
                    }
            return None

        except HttpError as e:
            print(f"YouTube API error: {e}")
            return None

    def get_channel_by_id(self, channel_id: str) -> Optional[Dict]:
        """Get detailed channel information by ID"""
        if not self.is_available():
            return None

        try:
            response = self.youtube.channels().list(
                part='snippet,statistics,brandingSettings',
                id=channel_id
            ).execute()

            if not response.get('items'):
                return None

            item = response['items'][0]
            snippet = item['snippet']
            stats = item['statistics']
            branding = item.get('brandingSettings', {})

            return {
                'id': channel_id,
                'title': snippet['title'],
                'description': snippet['description'],
                'subscribers': int(stats.get('subscriberCount', 0)),
                'total_videos': int(stats.get('videoCount', 0)),
                'total_views': int(stats.get('viewCount', 0)),
                'thumbnail': snippet.get('thumbnails', {}).get('high', {}).get('url', ''),
                'handle': branding.get('channel', {}).get('customUrl', ''),
                'country': snippet.get('country', ''),
                'language': snippet.get('defaultLanguage', 'en'),
                'created_date': snippet['publishedAt'][:10]
            }

        except HttpError as e:
            print(f"YouTube API error: {e}")
            return None

    def get_channel_videos(self, channel_id: str, max_results: int = 50) -> List[Dict]:
        """Get recent videos from a channel"""
        if not self.is_available():
            return []

        try:
            # Get uploads playlist ID
            channel_response = self.youtube.channels().list(
                part='contentDetails',
                id=channel_id
            ).execute()

            if not channel_response.get('items'):
                return []

            uploads_playlist_id = channel_response['items'][0]['contentDetails']['relatedPlaylists']['uploads']

            # Get videos from uploads playlist
            videos_response = self.youtube.playlistItems().list(
                part='snippet',
                playlistId=uploads_playlist_id,
                maxResults=max_results
            ).execute()

            video_ids = [item['snippet']['resourceId']['videoId'] for item in videos_response.get('items', [])]

            if not video_ids:
                return []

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
                    'thumbnail': snippet.get('thumbnails', {}).get('maxresdefault', {}).get('url', ''),
                    'status': 'optimized' if int(stats.get('viewCount', 0)) > 10000 else 'needs-optimization'
                })

            return videos

        except HttpError as e:
            print(f"YouTube API error: {e}")
            return []

    def get_channel_analytics(self, channel_id: str) -> Dict:
        """Get channel analytics and statistics"""
        if not self.is_available():
            return {}

        try:
            # Get current stats
            current_stats = self.get_channel_by_id(channel_id)
            if not current_stats:
                return {}

            # Get recent videos for engagement analysis
            videos = self.get_channel_videos(channel_id, 10)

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
                'estimated_watch_time_hours': int(current_stats['total_views'] * 0.65 / 3600),  # Estimate based on average retention
                'performance_score': self._calculate_performance_score(current_stats, engagement_rate)
            }

        except Exception as e:
            print(f"Analytics error: {e}")
            return {}

    def analyze_video_seo(self, video_id: str) -> Dict:
        """Analyze video SEO and provide optimization suggestions"""
        if not self.is_available():
            return {}

        try:
            video_response = self.youtube.videos().list(
                part='snippet,statistics',
                id=video_id
            ).execute()

            if not video_response.get('items'):
                return {}

            item = video_response['items'][0]
            snippet = item['snippet']
            stats = item['statistics']

            title = snippet['title']
            description = snippet['description']
            tags = snippet.get('tags', [])

            # SEO Analysis
            analysis = {
                'title_analysis': self._analyze_title(title),
                'description_analysis': self._analyze_description(description),
                'tags_analysis': self._analyze_tags(tags),
                'performance_metrics': {
                    'views': int(stats.get('viewCount', 0)),
                    'likes': int(stats.get('likeCount', 0)),
                    'comments': int(stats.get('commentCount', 0)),
                    'engagement_rate': self._calculate_engagement_rate(stats)
                },
                'optimization_suggestions': self._generate_optimization_suggestions(title, description, tags, stats)
            }

            return analysis

        except HttpError as e:
            print(f"SEO analysis error: {e}")
            return {}

    def _parse_duration(self, duration_str: str) -> str:
        """Parse ISO 8601 duration to MM:SS format"""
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
        # Base score components
        subscriber_score = min(stats['subscribers'] / 100000 * 30, 30)  # Max 30 points for subscribers
        video_count_score = min(stats['total_videos'] / 1000 * 20, 20)  # Max 20 points for video count
        engagement_score = min(engagement_rate * 5, 30)  # Max 30 points for engagement
        view_score = min(stats['total_views'] / 10000000 * 20, 20)  # Max 20 points for total views

        total_score = subscriber_score + video_count_score + engagement_score + view_score
        return int(min(total_score, 100))

    def _analyze_title(self, title: str) -> Dict:
        """Analyze video title for SEO"""
        word_count = len(title.split())
        char_count = len(title)

        issues = []
        suggestions = []
        score = 80  # Start with base score

        if char_count > 60:
            issues.append("Title too long (may be truncated in search)")
            suggestions.append("Keep title under 60 characters")
            score -= 10
        elif char_count < 30:
            issues.append("Title too short")
            suggestions.append("Use more descriptive keywords")
            score -= 5

        if word_count < 3:
            issues.append("Title too simple")
            suggestions.append("Add more relevant keywords")
            score -= 10

        # Check for emotional triggers
        emotional_words = ['amazing', 'incredible', 'secret', 'ultimate', 'best', 'top', 'complete']
        if not any(word.lower() in title.lower() for word in emotional_words):
            suggestions.append("Consider adding emotional triggers like 'Amazing', 'Ultimate', or 'Best'")
            score -= 5

        return {
            'score': max(score, 0),
            'word_count': word_count,
            'char_count': char_count,
            'issues': issues,
            'suggestions': suggestions
        }

    def _analyze_description(self, description: str) -> Dict:
        """Analyze video description for SEO"""
        char_count = len(description)
        word_count = len(description.split())

        issues = []
        suggestions = []
        score = 70  # Start with base score

        if char_count < 125:
            issues.append("Description too short")
            suggestions.append("Add more detail (aim for 125+ characters)")
            score -= 20
        elif char_count > 5000:
            issues.append("Description very long")
            suggestions.append("Consider making it more concise")
            score -= 5
        else:
            score += 10

        # Check for links
        if 'http' in description.lower():
            score += 5
        else:
            suggestions.append("Consider adding relevant links")

        # Check for timestamps
        if ':' in description and any(word in description.lower() for word in ['intro', 'chapter', 'section']):
            score += 10
        else:
            suggestions.append("Consider adding timestamps for better user experience")

        return {
            'score': max(score, 0),
            'char_count': char_count,
            'word_count': word_count,
            'issues': issues,
            'suggestions': suggestions
        }

    def _analyze_tags(self, tags: List[str]) -> Dict:
        """Analyze video tags for SEO"""
        tag_count = len(tags)

        issues = []
        suggestions = []
        score = 60  # Start with base score

        if tag_count == 0:
            issues.append("No tags used")
            suggestions.append("Add 5-10 relevant tags")
            score = 0
        elif tag_count < 5:
            issues.append("Too few tags")
            suggestions.append("Add more relevant tags (aim for 5-10)")
            score -= 20
        elif tag_count > 15:
            issues.append("Too many tags")
            suggestions.append("Focus on most relevant 10-15 tags")
            score -= 10
        else:
            score += 20

        # Check tag diversity
        total_chars = sum(len(tag) for tag in tags)
        avg_tag_length = total_chars / tag_count if tag_count > 0 else 0

        if avg_tag_length < 5:
            suggestions.append("Use longer, more specific tags")
            score -= 5

        return {
            'score': max(score, 0),
            'tag_count': tag_count,
            'avg_tag_length': round(avg_tag_length, 1),
            'issues': issues,
            'suggestions': suggestions
        }

    def _calculate_engagement_rate(self, stats: Dict) -> float:
        """Calculate engagement rate for a video"""
        views = int(stats.get('viewCount', 0))
        likes = int(stats.get('likeCount', 0))
        comments = int(stats.get('commentCount', 0))

        if views == 0:
            return 0.0

        return round((likes + comments) / views * 100, 2)

    def _generate_optimization_suggestions(self, title: str, description: str, tags: List[str], stats: Dict) -> List[str]:
        """Generate specific optimization suggestions"""
        suggestions = []

        views = int(stats.get('viewCount', 0))
        likes = int(stats.get('likeCount', 0))
        engagement_rate = self._calculate_engagement_rate(stats)

        if engagement_rate < 2:
            suggestions.append("Low engagement rate - consider more compelling titles and thumbnails")

        if views < 1000:
            suggestions.append("Low view count - optimize title and description with trending keywords")

        if len(tags) < 5:
            suggestions.append("Add more relevant tags to improve discoverability")

        if len(description) < 125:
            suggestions.append("Expand description with detailed explanation and relevant keywords")

        if 'subscribe' not in description.lower():
            suggestions.append("Add call-to-action in description (subscribe, like, comment)")

        return suggestions

# Global instance
youtube_service = YouTubeDataService()