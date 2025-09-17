"""
VidGenius AI - YouTube OAuth Integration Service
Handle Google OAuth2 authentication for accessing YouTube Studio data
"""

import asyncio
import httpx
import json
from typing import Dict, Any, Optional, List
from urllib.parse import urlencode, parse_qs, urlparse
import secrets
from datetime import datetime, timedelta
from app.core.config import settings


class YouTubeOAuthService:
    """YouTube OAuth2 service for accessing private YouTube Studio data"""

    def __init__(self):
        self.client_id = settings.GOOGLE_CLIENT_ID
        self.client_secret = settings.GOOGLE_CLIENT_SECRET
        self.redirect_uri = settings.GOOGLE_REDIRECT_URI
        self.scope = [
            'https://www.googleapis.com/auth/youtube.readonly',
            'https://www.googleapis.com/auth/youtube.force-ssl',
            'https://www.googleapis.com/auth/youtubepartner',
            'https://www.googleapis.com/auth/yt-analytics.readonly'
        ]
        self.auth_url = 'https://accounts.google.com/oauth2/auth'
        self.token_url = 'https://oauth2.googleapis.com/token'

    def is_configured(self) -> bool:
        """Check if OAuth is properly configured"""
        return bool(
            self.client_id and
            self.client_secret and
            self.redirect_uri and
            self.client_id != "your_google_oauth_client_id_here" and
            self.client_id != "your-google-oauth-client-id-here" and
            len(self.client_id) > 20  # Google client IDs are much longer
        )

    def generate_auth_url(self, state: Optional[str] = None) -> Dict[str, str]:
        """Generate OAuth authorization URL"""

        if not self.is_configured():
            return {"error": "OAuth not configured. Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET"}

        # Generate state parameter for CSRF protection
        if not state:
            state = secrets.token_urlsafe(32)

        auth_params = {
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'scope': ' '.join(self.scope),
            'response_type': 'code',
            'access_type': 'offline',  # To get refresh token
            'prompt': 'consent',  # Force consent screen to get refresh token
            'state': state
        }

        auth_url = f"{self.auth_url}?{urlencode(auth_params)}"

        return {
            "auth_url": auth_url,
            "state": state,
            "expires_in": 600  # Auth URL valid for 10 minutes
        }

    async def exchange_code_for_tokens(self, authorization_code: str, state: str) -> Dict[str, Any]:
        """Exchange authorization code for access and refresh tokens"""

        if not self.is_configured():
            return {"error": "OAuth not configured"}

        token_data = {
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'code': authorization_code,
            'grant_type': 'authorization_code',
            'redirect_uri': self.redirect_uri
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.token_url,
                    data=token_data,
                    headers={'Content-Type': 'application/x-www-form-urlencoded'}
                )

                if response.status_code != 200:
                    return {"error": f"Token exchange failed: {response.status_code}"}

                tokens = response.json()

                # Get user info and channel data
                user_info = await self.get_user_profile(tokens['access_token'])
                channel_info = await self.get_user_channels(tokens['access_token'])

                return {
                    "success": True,
                    "tokens": {
                        "access_token": tokens['access_token'],
                        "refresh_token": tokens.get('refresh_token'),
                        "expires_in": tokens.get('expires_in', 3600),
                        "expires_at": (datetime.now() + timedelta(seconds=tokens.get('expires_in', 3600))).isoformat(),
                        "scope": tokens.get('scope', ' '.join(self.scope))
                    },
                    "user_info": user_info,
                    "channels": channel_info.get("channels", []),
                    "state": state
                }

        except Exception as e:
            return {"error": f"Token exchange error: {str(e)}"}

    async def refresh_access_token(self, refresh_token: str) -> Dict[str, Any]:
        """Refresh access token using refresh token"""

        if not self.is_configured():
            return {"error": "OAuth not configured"}

        refresh_data = {
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'refresh_token': refresh_token,
            'grant_type': 'refresh_token'
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.token_url,
                    data=refresh_data,
                    headers={'Content-Type': 'application/x-www-form-urlencoded'}
                )

                if response.status_code != 200:
                    return {"error": f"Token refresh failed: {response.status_code}"}

                tokens = response.json()

                return {
                    "success": True,
                    "access_token": tokens['access_token'],
                    "expires_in": tokens.get('expires_in', 3600),
                    "expires_at": (datetime.now() + timedelta(seconds=tokens.get('expires_in', 3600))).isoformat(),
                    "scope": tokens.get('scope')
                }

        except Exception as e:
            return {"error": f"Token refresh error: {str(e)}"}

    async def get_user_profile(self, access_token: str) -> Dict[str, Any]:
        """Get user profile information"""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    'https://www.googleapis.com/oauth2/v2/userinfo',
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                if response.status_code == 200:
                    profile = response.json()
                    return {
                        "success": True,
                        "profile": {
                            "id": profile.get("id"),
                            "email": profile.get("email"),
                            "name": profile.get("name"),
                            "picture": profile.get("picture"),
                            "verified_email": profile.get("verified_email", False)
                        }
                    }
                else:
                    return {"error": "Failed to get user profile"}

        except Exception as e:
            return {"error": f"Profile fetch error: {str(e)}"}

    async def get_user_channels(self, access_token: str) -> Dict[str, Any]:
        """Get user's YouTube channels"""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    'https://www.googleapis.com/youtube/v3/channels',
                    params={
                        'part': 'snippet,contentDetails,statistics,brandingSettings',
                        'mine': 'true'
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                if response.status_code == 200:
                    data = response.json()

                    channels = []
                    for channel in data.get("items", []):
                        channels.append({
                            "id": channel["id"],
                            "title": channel["snippet"]["title"],
                            "description": channel["snippet"]["description"],
                            "custom_url": channel["snippet"].get("customUrl"),
                            "published_at": channel["snippet"]["publishedAt"],
                            "thumbnail": channel["snippet"]["thumbnails"]["default"]["url"],
                            "country": channel["snippet"].get("country"),
                            "default_language": channel["snippet"].get("defaultLanguage"),
                            "statistics": {
                                "subscriber_count": int(channel["statistics"].get("subscriberCount", 0)),
                                "video_count": int(channel["statistics"].get("videoCount", 0)),
                                "view_count": int(channel["statistics"].get("viewCount", 0))
                            },
                            "uploads_playlist_id": channel["contentDetails"]["relatedPlaylists"]["uploads"]
                        })

                    return {
                        "success": True,
                        "channels": channels,
                        "total_channels": len(channels)
                    }
                else:
                    return {"error": f"Failed to get channels: {response.status_code}"}

        except Exception as e:
            return {"error": f"Channels fetch error: {str(e)}"}

    async def get_channel_analytics(
        self,
        access_token: str,
        channel_id: str,
        start_date: str,
        end_date: str,
        metrics: List[str] = None
    ) -> Dict[str, Any]:
        """Get YouTube Analytics data for a channel"""

        if not metrics:
            metrics = [
                'views', 'comments', 'likes', 'dislikes', 'shares',
                'estimatedMinutesWatched', 'averageViewDuration',
                'subscribersGained', 'subscribersLost'
            ]

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    'https://youtubeanalytics.googleapis.com/v2/reports',
                    params={
                        'ids': f'channel=={channel_id}',
                        'startDate': start_date,
                        'endDate': end_date,
                        'metrics': ','.join(metrics),
                        'dimensions': 'day'
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                if response.status_code == 200:
                    analytics_data = response.json()

                    # Process analytics data
                    processed_analytics = self._process_analytics_data(analytics_data, metrics)

                    return {
                        "success": True,
                        "channel_id": channel_id,
                        "date_range": f"{start_date} to {end_date}",
                        "analytics": processed_analytics
                    }
                else:
                    return {"error": f"Analytics fetch failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"Analytics fetch error: {str(e)}"}

    async def get_video_analytics(
        self,
        access_token: str,
        video_id: str,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """Get detailed analytics for a specific video"""

        metrics = [
            'views', 'comments', 'likes', 'dislikes', 'shares',
            'estimatedMinutesWatched', 'averageViewDuration',
            'subscribersGained'
        ]

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    'https://youtubeanalytics.googleapis.com/v2/reports',
                    params={
                        'ids': f'channel==MINE',
                        'filters': f'video=={video_id}',
                        'startDate': start_date,
                        'endDate': end_date,
                        'metrics': ','.join(metrics)
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                if response.status_code == 200:
                    analytics_data = response.json()
                    processed_data = self._process_video_analytics(analytics_data, metrics)

                    return {
                        "success": True,
                        "video_id": video_id,
                        "date_range": f"{start_date} to {end_date}",
                        "analytics": processed_data
                    }
                else:
                    return {"error": f"Video analytics failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"Video analytics error: {str(e)}"}

    async def revoke_token(self, access_token: str) -> Dict[str, Any]:
        """Revoke access token"""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f'https://oauth2.googleapis.com/revoke?token={access_token}',
                    headers={'Content-Type': 'application/x-www-form-urlencoded'}
                )

                if response.status_code == 200:
                    return {"success": True, "message": "Token revoked successfully"}
                else:
                    return {"error": f"Token revocation failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"Token revocation error: {str(e)}"}

    def _process_analytics_data(self, raw_data: Dict[str, Any], metrics: List[str]) -> Dict[str, Any]:
        """Process raw analytics data into structured format"""

        if not raw_data.get("rows"):
            return {"error": "No analytics data available"}

        # Extract column headers
        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]

        # Process each row
        processed_rows = []
        for row in raw_data["rows"]:
            row_data = dict(zip(headers, row))
            processed_rows.append(row_data)

        # Calculate totals and averages
        totals = {}
        for metric in metrics:
            if metric in headers:
                values = [row.get(metric, 0) for row in processed_rows if isinstance(row.get(metric), (int, float))]
                if values:
                    totals[f"total_{metric}"] = sum(values)
                    totals[f"average_{metric}"] = sum(values) / len(values)

        return {
            "daily_data": processed_rows,
            "summary": totals,
            "date_range_days": len(processed_rows)
        }

    def _process_video_analytics(self, raw_data: Dict[str, Any], metrics: List[str]) -> Dict[str, Any]:
        """Process video-specific analytics data"""

        if not raw_data.get("rows") or not raw_data["rows"]:
            return {"error": "No video analytics data available"}

        # For video analytics, we typically get a single row with totals
        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]
        row = raw_data["rows"][0]

        analytics = dict(zip(headers, row))

        # Calculate derived metrics
        if analytics.get("views", 0) > 0:
            analytics["engagement_rate"] = (
                (analytics.get("likes", 0) + analytics.get("comments", 0)) /
                analytics["views"] * 100
            )
            analytics["like_ratio"] = analytics.get("likes", 0) / analytics["views"] * 100

        if analytics.get("estimatedMinutesWatched", 0) > 0:
            analytics["average_view_percentage"] = (
                analytics.get("averageViewDuration", 0) /
                (analytics.get("estimatedMinutesWatched", 1) / max(analytics.get("views", 1), 1)) * 100
            )

        return {
            "performance_metrics": analytics,
            "insights": self._generate_video_insights(analytics)
        }

    def _generate_video_insights(self, analytics: Dict[str, Any]) -> List[str]:
        """Generate insights based on video analytics"""

        insights = []

        engagement_rate = analytics.get("engagement_rate", 0)
        if engagement_rate > 5:
            insights.append("Excellent engagement rate - audience is highly engaged!")
        elif engagement_rate > 2:
            insights.append("Good engagement rate - content resonates with viewers")
        else:
            insights.append("Low engagement rate - consider more interactive content")

        avg_view_duration = analytics.get("averageViewDuration", 0)
        if avg_view_duration > 300:  # 5 minutes
            insights.append("Great audience retention - viewers watch for extended periods")
        elif avg_view_duration < 60:  # 1 minute
            insights.append("Low retention - consider improving intro and content structure")

        subscriber_growth = analytics.get("subscribersGained", 0)
        if subscriber_growth > analytics.get("views", 1) * 0.01:  # 1% conversion
            insights.append("Strong subscriber conversion - content drives channel growth")

        return insights


# Initialize global YouTube OAuth service
youtube_oauth = YouTubeOAuthService()