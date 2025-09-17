"""
VidGenius AI - YouTube Analytics API Integration
Real-time analytics data from YouTube Studio
"""

import asyncio
import httpx
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
import json
from app.core.config import settings

class YouTubeAnalyticsService:
    """YouTube Analytics API service for retrieving real analytics data"""

    def __init__(self):
        self.api_key = settings.YOUTUBE_API_KEY
        self.base_url = "https://youtubeanalytics.googleapis.com/v2"

    async def get_channel_analytics(
        self,
        access_token: str,
        channel_id: str,
        start_date: str,
        end_date: str,
        metrics: List[str] = None
    ) -> Dict[str, Any]:
        """Get comprehensive analytics for a YouTube channel"""

        if not metrics:
            metrics = [
                'views', 'comments', 'likes', 'dislikes', 'shares',
                'estimatedMinutesWatched', 'averageViewDuration',
                'subscribersGained', 'subscribersLost'
            ]

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/reports",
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
                    processed_analytics = self._process_channel_analytics(analytics_data, metrics)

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
                    f"{self.base_url}/reports",
                    params={
                        'ids': 'channel==MINE',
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

    async def get_revenue_analytics(
        self,
        access_token: str,
        channel_id: str,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """Get revenue and monetization analytics"""

        metrics = [
            'estimatedRevenue', 'adImpressions', 'cpm', 'playbackBasedCpm',
            'monetizedPlaybacks', 'playbackBasedCpm'
        ]

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/reports",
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
                    processed_data = self._process_revenue_analytics(analytics_data, metrics)

                    return {
                        "success": True,
                        "channel_id": channel_id,
                        "date_range": f"{start_date} to {end_date}",
                        "revenue_analytics": processed_data
                    }
                else:
                    return {"error": f"Revenue analytics failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"Revenue analytics error: {str(e)}"}

    async def get_audience_retention(
        self,
        access_token: str,
        video_id: str
    ) -> Dict[str, Any]:
        """Get audience retention data for a video"""

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/reports",
                    params={
                        'ids': 'channel==MINE',
                        'filters': f'video=={video_id}',
                        'metrics': 'audienceWatchRatio,relativeRetentionPerformance',
                        'dimensions': 'elapsedVideoTimeRatio'
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                if response.status_code == 200:
                    retention_data = response.json()
                    processed_retention = self._process_retention_data(retention_data)

                    return {
                        "success": True,
                        "video_id": video_id,
                        "retention_data": processed_retention
                    }
                else:
                    return {"error": f"Retention data failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"Retention data error: {str(e)}"}

    async def get_demographics_analytics(
        self,
        access_token: str,
        channel_id: str,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """Get audience demographics data"""

        try:
            async with httpx.AsyncClient() as client:
                # Get age group data
                age_response = await client.get(
                    f"{self.base_url}/reports",
                    params={
                        'ids': f'channel=={channel_id}',
                        'startDate': start_date,
                        'endDate': end_date,
                        'metrics': 'viewerPercentage',
                        'dimensions': 'ageGroup',
                        'sort': '-viewerPercentage'
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                # Get gender data
                gender_response = await client.get(
                    f"{self.base_url}/reports",
                    params={
                        'ids': f'channel=={channel_id}',
                        'startDate': start_date,
                        'endDate': end_date,
                        'metrics': 'viewerPercentage',
                        'dimensions': 'gender',
                        'sort': '-viewerPercentage'
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                # Get geography data
                geo_response = await client.get(
                    f"{self.base_url}/reports",
                    params={
                        'ids': f'channel=={channel_id}',
                        'startDate': start_date,
                        'endDate': end_date,
                        'metrics': 'views',
                        'dimensions': 'country',
                        'sort': '-views',
                        'maxResults': 10
                    },
                    headers={'Authorization': f'Bearer {access_token}'}
                )

                demographics = {}

                if age_response.status_code == 200:
                    demographics['age_groups'] = self._process_demographics_data(age_response.json())

                if gender_response.status_code == 200:
                    demographics['gender'] = self._process_demographics_data(gender_response.json())

                if geo_response.status_code == 200:
                    demographics['top_countries'] = self._process_demographics_data(geo_response.json())

                return {
                    "success": True,
                    "channel_id": channel_id,
                    "date_range": f"{start_date} to {end_date}",
                    "demographics": demographics
                }

        except Exception as e:
            return {"error": f"Demographics error: {str(e)}"}

    def _process_channel_analytics(self, raw_data: Dict[str, Any], metrics: List[str]) -> Dict[str, Any]:
        """Process raw channel analytics data"""

        if not raw_data.get("rows"):
            return {"error": "No analytics data available"}

        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]

        # Process daily data
        daily_data = []
        for row in raw_data["rows"]:
            row_data = dict(zip(headers, row))
            daily_data.append(row_data)

        # Calculate totals and trends
        totals = {}
        for metric in metrics:
            if metric in headers:
                values = [row.get(metric, 0) for row in daily_data if isinstance(row.get(metric), (int, float))]
                if values:
                    totals[f"total_{metric}"] = sum(values)
                    totals[f"average_{metric}"] = sum(values) / len(values)

                    # Calculate trend (last 7 days vs previous 7 days)
                    if len(values) >= 14:
                        recent_avg = sum(values[-7:]) / 7
                        previous_avg = sum(values[-14:-7]) / 7
                        trend = ((recent_avg - previous_avg) / previous_avg * 100) if previous_avg > 0 else 0
                        totals[f"{metric}_trend"] = round(trend, 2)

        return {
            "daily_data": daily_data,
            "summary": totals,
            "insights": self._generate_channel_insights(totals),
            "date_range_days": len(daily_data)
        }

    def _process_video_analytics(self, raw_data: Dict[str, Any], metrics: List[str]) -> Dict[str, Any]:
        """Process video-specific analytics data"""

        if not raw_data.get("rows") or not raw_data["rows"]:
            return {"error": "No video analytics data available"}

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

        return {
            "performance_metrics": analytics,
            "insights": self._generate_video_insights(analytics)
        }

    def _process_revenue_analytics(self, raw_data: Dict[str, Any], metrics: List[str]) -> Dict[str, Any]:
        """Process revenue analytics data"""

        if not raw_data.get("rows"):
            return {"error": "No revenue data available"}

        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]

        daily_revenue = []
        total_revenue = 0

        for row in raw_data["rows"]:
            row_data = dict(zip(headers, row))
            daily_revenue.append(row_data)
            total_revenue += row_data.get("estimatedRevenue", 0)

        return {
            "daily_revenue": daily_revenue,
            "total_revenue": total_revenue,
            "average_daily_revenue": total_revenue / len(daily_revenue) if daily_revenue else 0,
            "revenue_insights": self._generate_revenue_insights(total_revenue, daily_revenue)
        }

    def _process_retention_data(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process audience retention data"""

        if not raw_data.get("rows"):
            return {"error": "No retention data available"}

        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]
        retention_points = []

        for row in raw_data["rows"]:
            point = dict(zip(headers, row))
            retention_points.append(point)

        # Calculate average retention
        avg_retention = sum(point.get("audienceWatchRatio", 0) for point in retention_points) / len(retention_points)

        return {
            "retention_curve": retention_points,
            "average_retention": avg_retention,
            "retention_insights": self._generate_retention_insights(retention_points, avg_retention)
        }

    def _process_demographics_data(self, raw_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Process demographics data"""

        if not raw_data.get("rows"):
            return []

        headers = [header["name"] for header in raw_data.get("columnHeaders", [])]
        demographics = []

        for row in raw_data["rows"]:
            demo_data = dict(zip(headers, row))
            demographics.append(demo_data)

        return demographics

    def _generate_channel_insights(self, totals: Dict[str, Any]) -> List[str]:
        """Generate insights for channel analytics"""

        insights = []

        # Views trend insight
        views_trend = totals.get("views_trend", 0)
        if views_trend > 10:
            insights.append("📈 Great momentum! Your views are trending upward significantly.")
        elif views_trend > 0:
            insights.append("📊 Steady growth in viewership detected.")
        elif views_trend < -10:
            insights.append("📉 Views declining - consider reviewing recent content strategy.")

        # Engagement insight
        total_views = totals.get("total_views", 0)
        total_likes = totals.get("total_likes", 0)
        total_comments = totals.get("total_comments", 0)

        if total_views > 0:
            engagement_rate = ((total_likes + total_comments) / total_views) * 100
            if engagement_rate > 5:
                insights.append("🔥 Excellent engagement rate - your audience is highly engaged!")
            elif engagement_rate > 2:
                insights.append("👍 Good engagement rate - content resonates well with viewers.")

        # Subscriber growth insight
        subscriber_trend = totals.get("subscribersGained_trend", 0)
        if subscriber_trend > 20:
            insights.append("🚀 Exceptional subscriber growth - your channel is rapidly expanding!")

        return insights

    def _generate_video_insights(self, analytics: Dict[str, Any]) -> List[str]:
        """Generate insights for video analytics"""

        insights = []

        engagement_rate = analytics.get("engagement_rate", 0)
        if engagement_rate > 5:
            insights.append("⭐ Outstanding video performance with high engagement!")
        elif engagement_rate > 2:
            insights.append("✅ Good video engagement - audience is responding well.")
        else:
            insights.append("💡 Consider adding more interactive elements to boost engagement.")

        avg_view_duration = analytics.get("averageViewDuration", 0)
        if avg_view_duration > 300:  # 5 minutes
            insights.append("🎯 Great retention - viewers are watching for extended periods!")
        elif avg_view_duration < 60:  # 1 minute
            insights.append("⚡ Low retention - consider improving your video intro and pacing.")

        return insights

    def _generate_revenue_insights(self, total_revenue: float, daily_revenue: List[Dict]) -> List[str]:
        """Generate revenue insights"""

        insights = []

        if total_revenue > 100:
            insights.append("💰 Strong monetization performance!")
        elif total_revenue > 10:
            insights.append("📊 Moderate revenue generation - room for optimization.")
        else:
            insights.append("💡 Consider optimizing monetization strategies.")

        return insights

    def _generate_retention_insights(self, retention_points: List[Dict], avg_retention: float) -> List[str]:
        """Generate retention insights"""

        insights = []

        if avg_retention > 0.5:  # 50%+ retention
            insights.append("🎯 Excellent audience retention - your content holds viewer attention!")
        elif avg_retention > 0.3:  # 30%+ retention
            insights.append("📊 Good retention rate - audience finds your content valuable.")
        else:
            insights.append("⚡ Focus on improving content structure and pacing for better retention.")

        # Check for drop-off points
        if len(retention_points) > 1:
            max_drop = 0
            drop_point = 0

            for i in range(1, len(retention_points)):
                current_retention = retention_points[i].get("audienceWatchRatio", 0)
                previous_retention = retention_points[i-1].get("audienceWatchRatio", 0)
                drop = previous_retention - current_retention

                if drop > max_drop:
                    max_drop = drop
                    drop_point = retention_points[i].get("elapsedVideoTimeRatio", 0) * 100

            if max_drop > 0.2:  # 20% drop
                insights.append(f"📉 Significant viewer drop-off detected around {drop_point:.0f}% mark.")

        return insights


# Initialize global analytics service
youtube_analytics = YouTubeAnalyticsService()