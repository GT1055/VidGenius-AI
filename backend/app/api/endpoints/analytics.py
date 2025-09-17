from fastapi import APIRouter, Query
from typing import Optional, List
import random
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/status")
async def status():
    return {"status": "Analytics API ready"}

@router.get("/")
async def get_analytics(
    video_ids: Optional[List[str]] = Query(None),
    date_range: Optional[str] = Query("last_30_days"),
    metrics: Optional[List[str]] = Query(None)
):
    """Get analytics data for videos and channel performance"""

    # Generate sample analytics data
    analytics_data = {
        "status": "success",
        "date_range": date_range,
        "channel_metrics": {
            "total_views": random.randint(500000, 2000000),
            "total_subscribers": random.randint(10000, 100000),
            "total_videos": random.randint(50, 200),
            "average_engagement_rate": round(random.uniform(4.5, 12.8), 2),
            "total_watch_time_hours": random.randint(8000, 50000),
            "subscriber_growth": round(random.uniform(2.1, 15.3), 2)
        },
        "video_performance": {
            "top_performing_videos": [
                {
                    "video_id": "abc123",
                    "title": "How to Create Engaging YouTube Content",
                    "views": random.randint(10000, 100000),
                    "engagement_rate": round(random.uniform(8.2, 15.7), 2),
                    "watch_time_percentage": round(random.uniform(65.0, 85.0), 1)
                },
                {
                    "video_id": "def456",
                    "title": "YouTube SEO Tips for 2024",
                    "views": random.randint(5000, 80000),
                    "engagement_rate": round(random.uniform(6.1, 14.2), 2),
                    "watch_time_percentage": round(random.uniform(60.0, 82.0), 1)
                }
            ],
            "recent_videos_performance": [
                {
                    "video_id": "recent1",
                    "title": "Latest Upload Performance",
                    "published_date": (datetime.now() - timedelta(days=2)).isoformat(),
                    "views": random.randint(1000, 25000),
                    "likes": random.randint(50, 1500),
                    "comments": random.randint(10, 200),
                    "retention_rate": round(random.uniform(55.0, 78.0), 1)
                }
            ]
        },
        "audience_insights": {
            "demographics": {
                "age_groups": {
                    "18-24": random.randint(15, 35),
                    "25-34": random.randint(25, 45),
                    "35-44": random.randint(15, 30),
                    "45-54": random.randint(5, 20),
                    "55+": random.randint(2, 15)
                },
                "geographic_distribution": {
                    "India": random.randint(40, 70),
                    "United States": random.randint(8, 20),
                    "United Kingdom": random.randint(3, 12),
                    "Canada": random.randint(2, 8),
                    "Other": random.randint(5, 25)
                }
            },
            "watch_patterns": {
                "peak_hours": ["6PM-8PM IST", "9AM-11AM IST", "2PM-4PM IST"],
                "peak_days": ["Saturday", "Sunday", "Friday"],
                "average_session_duration": f"{random.randint(8, 18)} minutes",
                "mobile_vs_desktop": {
                    "mobile": random.randint(70, 85),
                    "desktop": random.randint(10, 25),
                    "tv": random.randint(3, 10)
                }
            }
        },
        "performance_trends": {
            "views_trend": round(random.uniform(-5.2, 25.8), 2),
            "subscriber_trend": round(random.uniform(1.2, 18.5), 2),
            "engagement_trend": round(random.uniform(-2.1, 12.3), 2),
            "watch_time_trend": round(random.uniform(0.5, 15.7), 2)
        },
        "recommendations": [
            {
                "type": "posting_schedule",
                "title": "Optimize Posting Times",
                "description": "Your audience is most active during 6-8 PM IST. Consider scheduling uploads during this window.",
                "priority": "high",
                "expected_impact": "+15% initial engagement"
            },
            {
                "type": "content_strategy",
                "title": "Focus on Educational Content",
                "description": "Your educational videos perform 40% better than entertainment content.",
                "priority": "medium",
                "expected_impact": "+22% average retention"
            },
            {
                "type": "thumbnail_optimization",
                "title": "Improve Thumbnail Click-Through Rate",
                "description": "Current CTR is below channel average. Consider A/B testing brighter thumbnails.",
                "priority": "high",
                "expected_impact": "+18% click-through rate"
            }
        ]
    }

    return analytics_data
