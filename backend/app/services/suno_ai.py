"""
VidGenius AI - Suno AI Integration
AI Music Generation for YouTube Content Creators
"""

import asyncio
import httpx
import json
from typing import List, Dict, Optional, Any
from enum import Enum
from datetime import datetime
import base64
import os
from app.core.config import settings


class MusicGenre(Enum):
    AMBIENT = "ambient"
    ELECTRONIC = "electronic"
    ACOUSTIC = "acoustic"
    CINEMATIC = "cinematic"
    UPBEAT = "upbeat"
    RELAXED = "relaxed"
    ENERGETIC = "energetic"
    DRAMATIC = "dramatic"
    CORPORATE = "corporate"
    GAMING = "gaming"
    VLOG = "vlog"
    TUTORIAL = "tutorial"


class MusicMood(Enum):
    HAPPY = "happy"
    CALM = "calm"
    EXCITING = "exciting"
    MYSTERIOUS = "mysterious"
    MOTIVATIONAL = "motivational"
    NOSTALGIC = "nostalgic"
    EPIC = "epic"
    PEACEFUL = "peaceful"


class MusicDuration(Enum):
    SHORT = 30  # 30 seconds
    MEDIUM = 60  # 1 minute
    LONG = 120  # 2 minutes
    EXTENDED = 180  # 3 minutes


class SunoAIService:
    """Suno AI service for music generation and audio optimization"""
    
    def __init__(self):
        self.api_key = settings.SUNO_API_KEY if hasattr(settings, 'SUNO_API_KEY') else None
        self.base_url = "https://api.suno.ai/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}" if self.api_key else "",
            "Content-Type": "application/json"
        }
        self.cost_per_generation = 0.003  # $0.003 per song
    
    async def generate_background_music(
        self, 
        prompt: str,
        genre: MusicGenre = MusicGenre.AMBIENT,
        mood: MusicMood = MusicMood.CALM,
        duration: MusicDuration = MusicDuration.MEDIUM,
        instrumental: bool = True
    ) -> Dict[str, Any]:
        """Generate background music for YouTube videos"""
        
        try:
            # Enhanced prompt with video context
            enhanced_prompt = f"""
            Create {genre.value} background music for YouTube content.
            Mood: {mood.value}
            Style: {'Instrumental only' if instrumental else 'With vocals'}
            Purpose: Background music for video content
            Duration: {duration.value} seconds
            
            Original prompt: {prompt}
            
            Requirements:
            - Suitable for background use (not overpowering)
            - Consistent volume levels
            - Smooth transitions
            - Copyright-free composition
            """
            
            async with httpx.AsyncClient(timeout=120.0) as client:
                payload = {
                    "prompt": enhanced_prompt.strip(),
                    "model": "chirp-v3-5",
                    "duration": duration.value,
                    "instrumental": instrumental,
                    "genre": genre.value,
                    "mood": mood.value,
                    "quality": "high",
                    "format": "mp3"
                }
                
                response = await client.post(
                    f"{self.base_url}/generate",
                    headers=self.headers,
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Process the generated music
                    return {
                        "success": True,
                        "music_id": result.get("id"),
                        "audio_url": result.get("audio_url"),
                        "duration": duration.value,
                        "genre": genre.value,
                        "mood": mood.value,
                        "prompt": prompt,
                        "cost": self.cost_per_generation,
                        "download_url": result.get("download_url"),
                        "waveform_url": result.get("waveform_url"),
                        "metadata": {
                            "sample_rate": result.get("sample_rate", 44100),
                            "bit_rate": result.get("bit_rate", 320),
                            "file_size": result.get("file_size"),
                            "created_at": datetime.now().isoformat()
                        },
                        "usage_tips": self._get_usage_tips(genre, mood, duration)
                    }
                else:
                    return {
                        "success": False,
                        "error": f"Suno AI API error: {response.status_code}",
                        "message": response.text
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": f"Music generation error: {str(e)}"
            }
    
    async def generate_intro_music(
        self,
        channel_name: str,
        video_topic: str,
        brand_style: str = "modern"
    ) -> Dict[str, Any]:
        """Generate custom intro music for YouTube channels"""
        
        intro_prompt = f"""
        Create a dynamic intro music for YouTube channel '{channel_name}'.
        Video topic: {video_topic}
        Brand style: {brand_style}
        
        Requirements:
        - 10-15 second duration
        - Strong opening hook
        - Brand-memorable melody
        - Energetic and engaging
        - Suitable for channel branding
        """
        
        return await self.generate_background_music(
            prompt=intro_prompt,
            genre=MusicGenre.ENERGETIC,
            mood=MusicMood.EXCITING,
            duration=MusicDuration.SHORT,
            instrumental=True
        )
    
    async def generate_outro_music(
        self,
        call_to_action: str = "subscribe",
        channel_vibe: str = "friendly"
    ) -> Dict[str, Any]:
        """Generate outro music with call-to-action feel"""
        
        outro_prompt = f"""
        Create outro music that encourages viewers to {call_to_action}.
        Channel vibe: {channel_vibe}
        
        Requirements:
        - 15-20 second duration
        - Motivational and engaging
        - Perfect for end screens
        - Encouraging viewer action
        - Memorable conclusion
        """
        
        return await self.generate_background_music(
            prompt=outro_prompt,
            genre=MusicGenre.UPBEAT,
            mood=MusicMood.MOTIVATIONAL,
            duration=MusicDuration.SHORT,
            instrumental=True
        )
    
    async def analyze_video_for_music(
        self,
        video_title: str,
        video_description: str,
        video_category: str,
        target_audience: str = "general"
    ) -> Dict[str, Any]:
        """Analyze video content and suggest appropriate music"""
        
        try:
            # AI-powered analysis to suggest music parameters
            content_analysis = {
                "video_title": video_title,
                "video_description": video_description[:500],
                "category": video_category,
                "target_audience": target_audience
            }
            
            # Suggest genre based on content
            suggested_genre = self._suggest_genre(video_category, video_title)
            suggested_mood = self._suggest_mood(video_title, video_description)
            suggested_duration = self._suggest_duration(video_category)
            
            # Generate multiple music suggestions
            music_suggestions = []
            
            for i in range(3):  # Generate 3 options
                suggestion = {
                    "option": i + 1,
                    "genre": suggested_genre,
                    "mood": suggested_mood,
                    "duration": suggested_duration,
                    "prompt": self._generate_music_prompt(
                        content_analysis, suggested_genre, suggested_mood
                    ),
                    "estimated_cost": self.cost_per_generation,
                    "best_for": self._get_use_case(suggested_genre, suggested_mood)
                }
                music_suggestions.append(suggestion)
            
            return {
                "success": True,
                "video_analysis": content_analysis,
                "music_suggestions": music_suggestions,
                "total_estimated_cost": len(music_suggestions) * self.cost_per_generation,
                "recommendations": {
                    "primary_genre": suggested_genre.value,
                    "primary_mood": suggested_mood.value,
                    "optimal_duration": suggested_duration.value,
                    "instrumental_recommended": True,
                    "volume_level": "background",  # 20-30% of main audio
                    "placement_tips": [
                        "Start music 2-3 seconds after intro",
                        "Lower volume during speech",
                        "Fade out before important points",
                        "Use consistent volume throughout"
                    ]
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Video analysis error: {str(e)}"
            }
    
    def _suggest_genre(self, category: str, title: str) -> MusicGenre:
        """Suggest music genre based on video content"""
        
        category_lower = category.lower()
        title_lower = title.lower()
        
        if "gaming" in category_lower or "game" in title_lower:
            return MusicGenre.GAMING
        elif "tutorial" in title_lower or "how to" in title_lower:
            return MusicGenre.TUTORIAL
        elif "vlog" in category_lower or "daily" in title_lower:
            return MusicGenre.VLOG
        elif "business" in category_lower or "corporate" in title_lower:
            return MusicGenre.CORPORATE
        elif "tech" in category_lower or "review" in title_lower:
            return MusicGenre.ELECTRONIC
        elif "nature" in title_lower or "relaxing" in title_lower:
            return MusicGenre.AMBIENT
        else:
            return MusicGenre.UPBEAT
    
    def _suggest_mood(self, title: str, description: str) -> MusicMood:
        """Suggest music mood based on content"""
        
        content = f"{title} {description}".lower()
        
        if any(word in content for word in ["exciting", "amazing", "incredible"]):
            return MusicMood.EXCITING
        elif any(word in content for word in ["calm", "peaceful", "relaxing"]):
            return MusicMood.CALM
        elif any(word in content for word in ["motivational", "inspiring", "success"]):
            return MusicMood.MOTIVATIONAL
        elif any(word in content for word in ["epic", "dramatic", "intense"]):
            return MusicMood.EPIC
        elif any(word in content for word in ["happy", "fun", "joy"]):
            return MusicMood.HAPPY
        else:
            return MusicMood.CALM
    
    def _suggest_duration(self, category: str) -> MusicDuration:
        """Suggest music duration based on video category"""
        
        if "shorts" in category.lower():
            return MusicDuration.SHORT
        elif "tutorial" in category.lower():
            return MusicDuration.LONG
        else:
            return MusicDuration.MEDIUM
    
    def _generate_music_prompt(
        self, 
        content_analysis: Dict, 
        genre: MusicGenre, 
        mood: MusicMood
    ) -> str:
        """Generate optimized prompt for music generation"""
        
        return f"""
        Background music for YouTube video: '{content_analysis['video_title']}'
        Category: {content_analysis['category']}
        Target audience: {content_analysis['target_audience']}
        
        Style: {genre.value} with {mood.value} mood
        Perfect for: Video background, non-intrusive, professional quality
        """
    
    def _get_usage_tips(
        self, 
        genre: MusicGenre, 
        mood: MusicMood, 
        duration: MusicDuration
    ) -> List[str]:
        """Get usage tips for generated music"""
        
        tips = [
            f"Perfect for {genre.value} content with {mood.value} atmosphere",
            f"Recommended duration: {duration.value} seconds",
            "Set volume to 20-30% of main audio",
            "Add fade-in/fade-out effects for smooth transitions",
            "Lower volume during important speech segments"
        ]
        
        # Genre-specific tips
        if genre == MusicGenre.TUTORIAL:
            tips.append("Ideal for educational content - non-distracting")
        elif genre == MusicGenre.VLOG:
            tips.append("Great for personal vlogs and lifestyle content")
        elif genre == MusicGenre.GAMING:
            tips.append("Perfect for gaming highlights and commentary")
        
        return tips
    
    def _get_use_case(self, genre: MusicGenre, mood: MusicMood) -> str:
        """Get primary use case for music combination"""
        
        use_cases = {
            (MusicGenre.AMBIENT, MusicMood.CALM): "Meditation, nature, relaxation videos",
            (MusicGenre.ELECTRONIC, MusicMood.EXCITING): "Tech reviews, product launches",
            (MusicGenre.UPBEAT, MusicMood.HAPPY): "Lifestyle vlogs, celebration content",
            (MusicGenre.CINEMATIC, MusicMood.EPIC): "Movie reviews, dramatic content",
            (MusicGenre.CORPORATE, MusicMood.MOTIVATIONAL): "Business, educational content"
        }
        
        return use_cases.get((genre, mood), "General background music")
    
    async def get_generation_status(self, music_id: str) -> Dict[str, Any]:
        """Check the status of music generation"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/generate/{music_id}",
                    headers=self.headers
                )
                
                if response.status_code == 200:
                    return response.json()
                else:
                    return {
                        "success": False,
                        "error": f"Status check failed: {response.status_code}"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": f"Status check error: {str(e)}"
            }
    
    async def get_service_status(self) -> Dict[str, Any]:
        """Get Suno AI service status and capabilities"""
        
        return {
            "service": "Suno AI Music Generation",
            "status": "active" if self.api_key else "inactive",
            "features": [
                "Background music generation",
                "Intro/outro music creation", 
                "Genre-specific composition",
                "Mood-based music creation",
                "YouTube-optimized audio",
                "Copyright-free music",
                "Multiple duration options",
                "High-quality MP3 output"
            ],
            "supported_genres": [genre.value for genre in MusicGenre],
            "supported_moods": [mood.value for mood in MusicMood],
            "cost_per_generation": self.cost_per_generation,
            "max_duration": 180,
            "audio_format": "MP3",
            "sample_rate": "44.1kHz",
            "api_configured": bool(self.api_key)
        }


# Create service instance
suno_service = SunoAIService()