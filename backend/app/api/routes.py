"""
VidGenius AI - API Routes
"""

from fastapi import APIRouter
from .endpoints import (
    auth, videos, youtube, ai, analytics, playlists, thumbnails, ab_testing,
    youtube_data, cross_platform, marketing_plans, creator_collaboration, podcast_optimization,
    audio_optimization, indian_music, bulk_operations, ai_testing, youtube_analytics
)

# Create main router
router = APIRouter()

# Include all endpoint routers
router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
router.include_router(youtube.router, prefix="/youtube", tags=["YouTube Integration"])
router.include_router(youtube_data.router, prefix="/youtube-data", tags=["YouTube Data API"])
router.include_router(cross_platform.router, prefix="/cross-platform", tags=["Cross-Platform Distribution"])
router.include_router(marketing_plans.router, prefix="/marketing-plans", tags=["Marketing Plans"])
router.include_router(creator_collaboration.router, prefix="/creator-collaboration", tags=["Creator Collaboration"])
router.include_router(podcast_optimization.router, prefix="/podcast-optimization", tags=["Podcast Optimization"])
router.include_router(audio_optimization.router, prefix="/audio-optimization", tags=["Audio Optimization"])
router.include_router(indian_music.router, prefix="/indian-music", tags=["Indian Music Generation"])
router.include_router(playlists.router, prefix="/playlists", tags=["Playlist Management"])
router.include_router(thumbnails.router, prefix="/thumbnails", tags=["Thumbnail Generation"])
router.include_router(ab_testing.router, prefix="/ab-testing", tags=["A/B Testing"])
router.include_router(bulk_operations.router, prefix="/bulk-operations", tags=["Bulk Operations"])
router.include_router(ai_testing.router, prefix="/ai-testing", tags=["AI-Powered Testing"])
router.include_router(videos.router, prefix="/videos", tags=["Videos"])
router.include_router(ai.router, prefix="/ai", tags=["AI Generation"])
router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
router.include_router(youtube_analytics.router, prefix="/youtube-analytics", tags=["YouTube Analytics"])