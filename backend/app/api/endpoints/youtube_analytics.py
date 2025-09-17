"""
YouTube Analytics API Endpoints
Real-time analytics data from YouTube Studio
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from datetime import datetime, timedelta
import json

from app.services.youtube_analytics import youtube_analytics
from app.services.youtube_oauth import youtube_oauth

router = APIRouter()

@router.get("/channel/{channel_id}/analytics")
async def get_channel_analytics(
    channel_id: str,
    access_token: str = Query(..., description="OAuth access token"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    metrics: Optional[str] = Query(None, description="Comma-separated metrics")
):
    """Get comprehensive analytics for a YouTube channel"""

    # Default to last 30 days if no dates provided
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    # Parse metrics
    metrics_list = metrics.split(",") if metrics else None

    try:
        result = await youtube_analytics.get_channel_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date,
            metrics=metrics_list
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analytics error: {str(e)}")

@router.get("/video/{video_id}/analytics")
async def get_video_analytics(
    video_id: str,
    access_token: str = Query(..., description="OAuth access token"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
):
    """Get detailed analytics for a specific video"""

    # Default to last 30 days if no dates provided
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    try:
        result = await youtube_analytics.get_video_analytics(
            access_token=access_token,
            video_id=video_id,
            start_date=start_date,
            end_date=end_date
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Video analytics error: {str(e)}")

@router.get("/channel/{channel_id}/revenue")
async def get_revenue_analytics(
    channel_id: str,
    access_token: str = Query(..., description="OAuth access token"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
):
    """Get revenue and monetization analytics"""

    # Default to last 30 days if no dates provided
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    try:
        result = await youtube_analytics.get_revenue_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Revenue analytics error: {str(e)}")

@router.get("/video/{video_id}/retention")
async def get_audience_retention(
    video_id: str,
    access_token: str = Query(..., description="OAuth access token")
):
    """Get audience retention data for a video"""

    try:
        result = await youtube_analytics.get_audience_retention(
            access_token=access_token,
            video_id=video_id
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Retention data error: {str(e)}")

@router.get("/channel/{channel_id}/demographics")
async def get_demographics_analytics(
    channel_id: str,
    access_token: str = Query(..., description="OAuth access token"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
):
    """Get audience demographics data"""

    # Default to last 30 days if no dates provided
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    try:
        result = await youtube_analytics.get_demographics_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Demographics error: {str(e)}")

@router.get("/realtime/overview")
async def get_realtime_overview(
    access_token: str = Query(..., description="OAuth access token"),
    channel_id: str = Query(..., description="Channel ID")
):
    """Get real-time overview combining multiple analytics"""

    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

    try:
        # Get channel analytics for last 7 days
        channel_result = await youtube_analytics.get_channel_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date
        )

        # Get demographics data
        demographics_result = await youtube_analytics.get_demographics_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date
        )

        return {
            "success": True,
            "channel_id": channel_id,
            "period": "last_7_days",
            "overview": {
                "performance": channel_result.get("analytics", {}),
                "demographics": demographics_result.get("demographics", {}),
                "generated_at": datetime.now().isoformat()
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Real-time overview error: {str(e)}")

@router.post("/generate-report")
async def generate_analytics_report(
    request_data: dict
):
    """Generate a comprehensive analytics report"""

    access_token = request_data.get("access_token")
    channel_id = request_data.get("channel_id")
    report_type = request_data.get("report_type", "monthly")  # weekly, monthly, quarterly

    if not access_token or not channel_id:
        raise HTTPException(status_code=400, detail="Missing access_token or channel_id")

    # Calculate date range based on report type
    end_date = datetime.now()
    if report_type == "weekly":
        start_date = end_date - timedelta(days=7)
    elif report_type == "monthly":
        start_date = end_date - timedelta(days=30)
    elif report_type == "quarterly":
        start_date = end_date - timedelta(days=90)
    else:
        start_date = end_date - timedelta(days=30)

    start_date_str = start_date.strftime("%Y-%m-%d")
    end_date_str = end_date.strftime("%Y-%m-%d")

    try:
        # Gather all analytics data
        channel_analytics = await youtube_analytics.get_channel_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date_str,
            end_date=end_date_str
        )

        demographics = await youtube_analytics.get_demographics_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date_str,
            end_date=end_date_str
        )

        revenue = await youtube_analytics.get_revenue_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date_str,
            end_date=end_date_str
        )

        # Compile comprehensive report
        report = {
            "success": True,
            "report_metadata": {
                "channel_id": channel_id,
                "report_type": report_type,
                "date_range": f"{start_date_str} to {end_date_str}",
                "generated_at": datetime.now().isoformat()
            },
            "performance_summary": channel_analytics.get("analytics", {}),
            "audience_demographics": demographics.get("demographics", {}),
            "monetization": revenue.get("revenue_analytics", {}),
            "executive_summary": {
                "key_highlights": _generate_executive_summary(
                    channel_analytics.get("analytics", {}),
                    demographics.get("demographics", {}),
                    revenue.get("revenue_analytics", {})
                )
            }
        }

        return report

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Report generation error: {str(e)}")

def _generate_executive_summary(performance: dict, demographics: dict, revenue: dict) -> List[str]:
    """Generate executive summary highlights"""

    highlights = []

    # Performance highlights
    total_views = performance.get("summary", {}).get("total_views", 0)
    if total_views > 100000:
        highlights.append(f"🎯 Strong performance with {total_views:,} total views")

    views_trend = performance.get("summary", {}).get("views_trend", 0)
    if views_trend > 10:
        highlights.append(f"📈 Views trending upward by {views_trend:.1f}%")

    # Demographics highlights
    top_countries = demographics.get("top_countries", [])
    if top_countries:
        top_country = top_countries[0].get("country", "Unknown")
        highlights.append(f"🌍 Top audience geography: {top_country}")

    # Revenue highlights
    total_revenue = revenue.get("total_revenue", 0)
    if total_revenue > 50:
        highlights.append(f"💰 Revenue generated: ${total_revenue:.2f}")

    return highlights[:5]  # Limit to top 5 highlights