"""
VidGenius AI - Audio Optimization API Endpoints
YouTube Audio Enhancement and Music Generation
"""

from typing import Optional, List
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, HttpUrl

from app.services.suno_ai import suno_service, MusicGenre, MusicMood, MusicDuration
from app.services.audio_optimizer import audio_optimizer

router = APIRouter()


# Request Models
class MusicGenerationRequest(BaseModel):
    prompt: str
    genre: str = "ambient"
    mood: str = "calm"
    duration: int = 60
    instrumental: bool = True
    video_context: Optional[str] = None


class IntroMusicRequest(BaseModel):
    channel_name: str
    video_topic: str
    brand_style: str = "modern"


class OutroMusicRequest(BaseModel):
    call_to_action: str = "subscribe"
    channel_vibe: str = "friendly"


class AudioAnalysisRequest(BaseModel):
    video_url: HttpUrl
    extract_audio: bool = True
    detailed_analysis: bool = True


class MusicSuggestionRequest(BaseModel):
    video_title: str
    video_description: str
    video_category: str
    target_audience: str = "general"


class AudioMasteringRequest(BaseModel):
    audio_file_url: HttpUrl
    mastering_style: str = "youtube"
    target_loudness: float = -16.0


# Audio Optimization Endpoints
@router.get("/status")
async def get_audio_optimization_status():
    """Get audio optimization service status"""
    try:
        suno_status = await suno_service.get_service_status()
        audio_status = await audio_optimizer.get_service_status()
        
        return {
            "status": "active",
            "services": {
                "suno_ai": suno_status,
                "audio_optimizer": audio_status
            },
            "capabilities": [
                "YouTube audio analysis",
                "AI music generation", 
                "Professional audio mastering",
                "Multi-language audio optimization",
                "Background music suggestions",
                "Intro/outro music creation"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-video-audio")
async def analyze_video_audio(request: AudioAnalysisRequest):
    """Analyze YouTube video audio quality and provide optimization recommendations"""
    try:
        analysis = await audio_optimizer.analyze_youtube_video_audio(
            video_url=str(request.video_url),
            extract_audio=request.extract_audio
        )
        
        if not analysis.get("success", False):
            raise HTTPException(status_code=400, detail=analysis.get("error", "Analysis failed"))
        
        return {
            "success": True,
            "analysis": analysis,
            "recommendations": {
                "priority_actions": analysis["optimization_recommendations"]["immediate_fixes"][:2],
                "enhancement_suggestions": analysis["optimization_recommendations"]["enhancements"],
                "professional_options": analysis["optimization_recommendations"]["professional_options"],
                "next_steps": analysis["next_steps"]
            },
            "scoring": {
                "overall_score": analysis["audio_analysis"]["overall_score"],
                "quality_rating": analysis["audio_analysis"]["quality_rating"],
                "youtube_compliant": analysis["audio_analysis"]["youtube_compliance"]
            },
            "cost_estimates": analysis["estimated_costs"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-background-music")
async def generate_background_music(request: MusicGenerationRequest):
    """Generate AI background music for YouTube videos"""
    try:
        # Convert string enums to proper enum values
        genre = MusicGenre(request.genre.lower())
        mood = MusicMood(request.mood.lower())
        duration = MusicDuration(request.duration)
        
        result = await suno_service.generate_background_music(
            prompt=request.prompt,
            genre=genre,
            mood=mood,
            duration=duration,
            instrumental=request.instrumental
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Music generation failed"))
        
        return {
            "success": True,
            "music": result,
            "usage_guidelines": {
                "volume_recommendation": "Set to 20-30% of main audio",
                "placement_tips": result.get("usage_tips", []),
                "youtube_optimization": "Enhances watch time and engagement"
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid enum value: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-intro-music")
async def generate_intro_music(request: IntroMusicRequest):
    """Generate custom intro music for YouTube channels"""
    try:
        result = await suno_service.generate_intro_music(
            channel_name=request.channel_name,
            video_topic=request.video_topic,
            brand_style=request.brand_style
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Intro music generation failed"))
        
        return {
            "success": True,
            "intro_music": result,
            "branding_tips": [
                "Use consistently across all videos",
                "Keep volume prominent for brand recognition",
                "Consider adding channel name voiceover",
                "Perfect for building channel identity"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-outro-music")
async def generate_outro_music(request: OutroMusicRequest):
    """Generate outro music with call-to-action feel"""
    try:
        result = await suno_service.generate_outro_music(
            call_to_action=request.call_to_action,
            channel_vibe=request.channel_vibe
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Outro music generation failed"))
        
        return {
            "success": True,
            "outro_music": result,
            "cta_optimization": [
                f"Perfect for encouraging viewers to {request.call_to_action}",
                "Use with end screen elements",
                "Fade in during last 20 seconds",
                "Maintain energy to drive action"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/suggest-music-for-video")
async def suggest_music_for_video(request: MusicSuggestionRequest):
    """Analyze video content and suggest appropriate background music"""
    try:
        suggestions = await suno_service.analyze_video_for_music(
            video_title=request.video_title,
            video_description=request.video_description,
            video_category=request.video_category,
            target_audience=request.target_audience
        )
        
        if not suggestions.get("success", False):
            raise HTTPException(status_code=400, detail=suggestions.get("error", "Music suggestion failed"))
        
        return {
            "success": True,
            "video_analysis": suggestions["video_analysis"],
            "music_suggestions": suggestions["music_suggestions"],
            "recommendations": suggestions["recommendations"],
            "cost_estimate": suggestions["total_estimated_cost"],
            "implementation_guide": [
                "Choose the suggestion that best fits your content style",
                "Generate 2-3 options to test with your audience",
                "Use A/B testing to measure engagement impact",
                "Consider creating a music library for consistent branding"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/master-audio")
async def master_audio_with_landr(request: AudioMasteringRequest):
    """Master audio using LANDR AI for professional quality"""
    try:
        result = await audio_optimizer.optimize_audio_with_landr(
            audio_file_url=str(request.audio_file_url),
            mastering_style=request.mastering_style
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Audio mastering failed"))
        
        return {
            "success": True,
            "mastered_audio": result,
            "quality_improvements": result.get("improvements", {}),
            "before_after_comparison": result.get("before_after_comparison", {}),
            "professional_benefits": [
                "YouTube-optimized loudness levels",
                "Enhanced clarity and punch",
                "Consistent audio throughout video",
                "Professional studio sound quality"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/music-genres")
async def get_supported_music_genres():
    """Get list of supported music genres"""
    return {
        "success": True,
        "genres": [
            {"value": genre.value, "name": genre.value.title(), "best_for": _get_genre_description(genre)}
            for genre in MusicGenre
        ]
    }


@router.get("/music-moods")
async def get_supported_music_moods():
    """Get list of supported music moods"""
    return {
        "success": True,
        "moods": [
            {"value": mood.value, "name": mood.value.title(), "description": _get_mood_description(mood)}
            for mood in MusicMood
        ]
    }


@router.get("/generation-status/{music_id}")
async def get_music_generation_status(music_id: str):
    """Check the status of music generation"""
    try:
        status = await suno_service.get_generation_status(music_id)
        return {"success": True, "status": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/audio-quality-benchmark")
async def get_audio_quality_benchmark():
    """Get audio quality benchmarks and YouTube standards"""
    return {
        "success": True,
        "youtube_standards": {
            "recommended_loudness": "-16 LUFS",
            "peak_level": "Below -1.0 dB",
            "sample_rate": "44.1 kHz or 48 kHz",
            "bit_rate": "128 kbps minimum, 320 kbps recommended",
            "dynamic_range": "6-12 LU for content, 12+ LU for music"
        },
        "quality_scoring": {
            "excellent": "90-100 points - Professional quality",
            "good": "75-89 points - High quality, minor improvements possible",
            "fair": "60-74 points - Adequate quality, optimization recommended",
            "poor": "Below 60 points - Significant improvement needed"
        },
        "common_issues": [
            {"issue": "Low volume", "solution": "Normalize to -16 LUFS", "impact": "High"},
            {"issue": "Background noise", "solution": "Apply noise reduction", "impact": "Medium"},
            {"issue": "Audio clipping", "solution": "Reduce gain, apply limiter", "impact": "High"},
            {"issue": "Inconsistent levels", "solution": "Use compressor/normalizer", "impact": "Medium"},
            {"issue": "Missing background music", "solution": "Add subtle background music", "impact": "Low"}
        ]
    }


@router.post("/bulk-audio-analysis")
async def bulk_audio_analysis(
    video_urls: List[HttpUrl],
    extract_audio: bool = False
):
    """Analyze multiple YouTube videos for audio quality"""
    try:
        if len(video_urls) > 10:
            raise HTTPException(status_code=400, detail="Maximum 10 videos per batch")
        
        results = []
        for video_url in video_urls:
            analysis = await audio_optimizer.analyze_youtube_video_audio(
                video_url=str(video_url),
                extract_audio=extract_audio
            )
            results.append({
                "video_url": str(video_url),
                "analysis": analysis
            })
        
        # Calculate batch statistics
        scores = [r["analysis"]["audio_analysis"]["overall_score"] for r in results if r["analysis"].get("success")]
        batch_stats = {
            "total_videos": len(video_urls),
            "successful_analyses": len(scores),
            "average_score": sum(scores) / len(scores) if scores else 0,
            "best_score": max(scores) if scores else 0,
            "worst_score": min(scores) if scores else 0
        }
        
        return {
            "success": True,
            "batch_results": results,
            "batch_statistics": batch_stats,
            "recommendations": _get_batch_recommendations(batch_stats)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Helper functions
def _get_genre_description(genre: MusicGenre) -> str:
    """Get description for music genre"""
    descriptions = {
        MusicGenre.AMBIENT: "Relaxing background music, perfect for meditation and nature content",
        MusicGenre.ELECTRONIC: "Modern electronic sounds, great for tech and gaming content",
        MusicGenre.ACOUSTIC: "Natural instruments, ideal for lifestyle and personal vlogs",
        MusicGenre.CINEMATIC: "Epic and dramatic, perfect for storytelling and movie reviews",
        MusicGenre.UPBEAT: "Energetic and positive, great for motivational and fitness content",
        MusicGenre.CORPORATE: "Professional background music for business and educational content",
        MusicGenre.GAMING: "Dynamic gaming-focused music for gameplay and commentary",
        MusicGenre.VLOG: "Casual and friendly music perfect for personal vlogs",
        MusicGenre.TUTORIAL: "Non-distracting background music for educational content"
    }
    return descriptions.get(genre, "Versatile background music")


def _get_mood_description(mood: MusicMood) -> str:
    """Get description for music mood"""
    descriptions = {
        MusicMood.HAPPY: "Uplifting and joyful atmosphere",
        MusicMood.CALM: "Peaceful and relaxing feeling",
        MusicMood.EXCITING: "High energy and thrilling vibe",
        MusicMood.MYSTERIOUS: "Intriguing and suspenseful mood",
        MusicMood.MOTIVATIONAL: "Inspiring and empowering energy",
        MusicMood.NOSTALGIC: "Warm and reminiscent feeling",
        MusicMood.EPIC: "Grand and cinematic atmosphere",
        MusicMood.PEACEFUL: "Serene and tranquil mood"
    }
    return descriptions.get(mood, "Balanced emotional tone")


def _get_batch_recommendations(stats: dict) -> List[str]:
    """Get recommendations based on batch analysis"""
    recommendations = []
    
    avg_score = stats["average_score"]
    
    if avg_score < 60:
        recommendations.extend([
            "🚨 Critical: Multiple videos have poor audio quality",
            "🎯 Priority: Focus on basic audio improvement techniques",
            "💡 Consider investing in better recording equipment",
            "🔧 Apply consistent audio processing across all content"
        ])
    elif avg_score < 75:
        recommendations.extend([
            "⚡ Opportunity: Moderate audio quality with room for improvement", 
            "🎵 Consider adding background music to enhance engagement",
            "🔧 Apply recommended optimization techniques",
            "📈 Monitor audience retention improvements"
        ])
    else:
        recommendations.extend([
            "✅ Good: Overall audio quality is solid",
            "🎯 Focus on consistency across all videos",
            "📊 Use best-performing videos as templates",
            "🎵 Consider advanced enhancements for competitive edge"
        ])
    
    return recommendations