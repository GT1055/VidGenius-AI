"""
VidGenius AI - Indian Music Engine API Endpoints
Advanced Indian Music Generation with Cultural Context
"""

from typing import Optional, List
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.indian_music_engine import indian_music_engine
from app.services.suno_ai import MusicGenre, MusicMood, MusicDuration

router = APIRouter()


# Request Models
class IndianMusicGenerationRequest(BaseModel):
    prompt: str = Field(..., description="Description of the music you want to create")
    language: str = Field("hindi", description="Primary language for the music")
    genre: str = Field("bollywood", description="Indian music genre")
    festival: Optional[str] = Field(None, description="Festival or occasion context")
    region: Optional[str] = Field(None, description="Regional style preference")
    mood: str = Field("happy", description="Emotional mood of the music")
    duration: int = Field(60, description="Duration in seconds")
    instrumental: bool = Field(True, description="Generate instrumental version")
    include_lyrics: bool = Field(False, description="Generate lyrics along with music")


class CulturalMusicRequest(BaseModel):
    content_type: str = Field(..., description="Type of content (educational, devotional, celebration)")
    target_culture: str = Field(..., description="Target cultural context")
    occasion: Optional[str] = Field(None, description="Specific occasion or event")
    age_group: str = Field("all", description="Target age group")
    region: Optional[str] = Field(None, description="Specific regional preference")


class FestivalMusicRequest(BaseModel):
    festival_name: str = Field(..., description="Name of the Indian festival")
    celebration_type: str = Field("traditional", description="Type of celebration")
    duration: int = Field(90, description="Duration in seconds")
    include_chants: bool = Field(False, description="Include traditional chants")


class RegionalMusicRequest(BaseModel):
    state: str = Field(..., description="Indian state for regional music")
    folk_style: bool = Field(True, description="Use traditional folk elements")
    modern_fusion: bool = Field(False, description="Add modern fusion elements")
    language: Optional[str] = Field(None, description="Regional language preference")


class LyricsGenerationRequest(BaseModel):
    theme: str = Field(..., description="Theme for the lyrics")
    language: str = Field("hindi", description="Language for lyrics")
    song_type: str = Field("devotional", description="Type of song")
    verse_count: int = Field(2, description="Number of verses")
    include_chorus: bool = Field(True, description="Include chorus")


# Indian Music Engine Endpoints
@router.get("/status")
async def get_indian_music_status():
    """Get Indian music generation service status"""
    try:
        status = await indian_music_engine.get_service_status()
        return {
            "status": "active",
            "service": status,
            "cultural_capabilities": [
                "10+ Indian languages support",
                "12+ traditional genres",
                "15+ festival-specific music",
                "Regional cultural context",
                "Multilingual lyrics generation",
                "Cultural suitability analysis"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-indian-music")
async def generate_indian_music(request: IndianMusicGenerationRequest):
    """Generate Indian music with cultural context"""
    try:
        # Convert string inputs to enum values
        from app.services.indian_music_engine import IndianLanguage, IndianFestival
        
        # Map language string to enum
        language_enum = IndianLanguage.HINDI  # default
        try:
            language_enum = IndianLanguage(request.language.lower())
        except ValueError:
            pass
        
        # Map festival string to enum if provided
        festival_enum = None
        if request.festival:
            try:
                festival_enum = IndianFestival(request.festival.lower())
            except ValueError:
                pass
        
        result = await indian_music_engine.generate_regional_background_music(
            content_type=request.prompt,
            language=language_enum,
            region=request.region or "north_india",
            festival=festival_enum,
            duration=request.duration
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Music generation failed"))
        
        # Add lyrics if requested
        if request.include_lyrics and not request.instrumental:
            lyrics_result = await indian_music_engine.generate_multilingual_lyrics(
                theme=request.prompt,
                language=request.language,
                genre=request.genre,
                mood=request.mood
            )
            result["lyrics"] = lyrics_result.get("lyrics", {})
        
        return {
            "success": True,
            "indian_music": result,
            "cultural_context": result.get("cultural_analysis", {}),
            "usage_guidelines": {
                "cultural_sensitivity": "Music created with appropriate cultural context",
                "regional_relevance": f"Optimized for {request.region or 'pan-Indian'} audience",
                "language_authenticity": f"Generated in authentic {request.language} style",
                "festival_appropriateness": result.get("festival_suitability", "general")
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-festival-music")
async def generate_festival_music(request: FestivalMusicRequest):
    """Generate music for specific Indian festivals"""
    try:
        # Convert festival string to enum
        from app.services.indian_music_engine import IndianFestival, IndianLanguage
        
        festival_enum = IndianFestival.DIWALI  # default
        try:
            festival_enum = IndianFestival(request.festival_name.lower())
        except ValueError:
            pass
        
        result = await indian_music_engine.generate_festival_music(
            festival=festival_enum,
            language=IndianLanguage.HINDI,
            music_purpose="background",
            duration=request.duration
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Festival music generation failed"))
        
        return {
            "success": True,
            "festival_music": result,
            "cultural_significance": result.get("festival_context", {}),
            "usage_tips": [
                f"Perfect for {request.festival_name} celebrations",
                "Culturally appropriate and respectful",
                "Can be used for family gatherings and community events",
                "Enhances festive atmosphere and engagement"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-regional-music")
async def generate_regional_music(request: RegionalMusicRequest):
    """Generate music with specific regional Indian characteristics"""
    try:
        # Generate regional music using the existing method with adapted parameters
        result = await indian_music_engine.generate_regional_background_music(
            prompt=f"Traditional {request.state} music with {'folk elements' if request.folk_style else 'classical elements'}",
            language=request.language or "hindi",
            genre="folk" if request.folk_style else "classical",
            region=request.state.lower().replace(" ", "_"),
            mood="traditional",
            duration=90,
            festival=None
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Regional music generation failed"))
        
        return {
            "success": True,
            "regional_music": result,
            "cultural_authenticity": result.get("regional_analysis", {}),
            "local_relevance": [
                f"Authentic {request.state} musical elements",
                "Traditional instruments and scales",
                "Regional language integration",
                "Cultural context preservation"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-content-for-indian-music")
async def analyze_content_for_indian_music(request: CulturalMusicRequest):
    """Analyze content and suggest appropriate Indian music"""
    try:
        # Analyze cultural suitability and provide suggestions
        cultural_analysis = await indian_music_engine.analyze_cultural_suitability(
            content_description=f"{request.content_type} content for {request.target_culture} audience",
            target_culture=request.target_culture,
            occasion=request.occasion or "general",
            region=request.region
        )
        
        # Create suggestions based on the analysis
        suggestions = {
            "success": True,
            "content_analysis": {
                "content_type": request.content_type,
                "target_culture": request.target_culture,
                "age_group": request.age_group,
                "occasion": request.occasion
            },
            "music_suggestions": cultural_analysis.get("recommendations", []),
            "cultural_context": cultural_analysis.get("cultural_analysis", {})
        }
        
        if not suggestions.get("success", False):
            raise HTTPException(status_code=400, detail=suggestions.get("error", "Content analysis failed"))
        
        return {
            "success": True,
            "content_analysis": suggestions["content_analysis"],
            "music_recommendations": suggestions["music_suggestions"],
            "cultural_guidance": suggestions["cultural_context"],
            "implementation_strategy": [
                "Choose music that resonates with target demographic",
                "Consider regional preferences and cultural sensitivities",
                "Test with small audience segments first",
                "Adapt based on cultural feedback and engagement"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-multilingual-lyrics")
async def generate_multilingual_lyrics(request: LyricsGenerationRequest):
    """Generate lyrics in Indian languages"""
    try:
        # Convert language string to enum
        from app.services.indian_music_engine import IndianLanguage
        
        language_enum = IndianLanguage.HINDI  # default
        try:
            language_enum = IndianLanguage(request.language.lower())
        except ValueError:
            pass
        
        result = await indian_music_engine.generate_multilingual_lyrics(
            topic=request.theme,
            language=language_enum,
            content_type=request.song_type,
            rhyme_scheme="AABA"
        )
        
        if not result.get("success", False):
            raise HTTPException(status_code=400, detail=result.get("error", "Lyrics generation failed"))
        
        return {
            "success": True,
            "lyrics": result,
            "language_quality": {
                "authenticity": "Native-level language generation",
                "cultural_appropriateness": "Contextually suitable expressions",
                "poetic_structure": "Traditional Indian poetry patterns",
                "pronunciation_guide": "Available for complex words"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/supported-languages")
async def get_supported_indian_languages():
    """Get list of supported Indian languages"""
    return {
        "success": True,
        "languages": [
            {"code": "hi", "name": "Hindi", "script": "Devanagari", "speakers": "600M+"},
            {"code": "ta", "name": "Tamil", "script": "Tamil", "speakers": "75M+"},
            {"code": "te", "name": "Telugu", "script": "Telugu", "speakers": "95M+"},
            {"code": "bn", "name": "Bengali", "script": "Bengali", "speakers": "300M+"},
            {"code": "mr", "name": "Marathi", "script": "Devanagari", "speakers": "83M+"},
            {"code": "gu", "name": "Gujarati", "script": "Gujarati", "speakers": "56M+"},
            {"code": "kn", "name": "Kannada", "script": "Kannada", "speakers": "44M+"},
            {"code": "ml", "name": "Malayalam", "script": "Malayalam", "speakers": "34M+"},
            {"code": "pa", "name": "Punjabi", "script": "Gurmukhi", "speakers": "33M+"},
            {"code": "or", "name": "Odia", "script": "Odia", "speakers": "37M+"}
        ],
        "total_speakers": "1.2B+ people covered",
        "regional_variants": "Multiple dialects supported for each language"
    }


@router.get("/supported-genres")
async def get_supported_indian_genres():
    """Get list of supported Indian music genres"""
    return {
        "success": True,
        "genres": [
            {"name": "bollywood", "description": "Modern Hindi film music", "popularity": "Very High"},
            {"name": "classical", "description": "Indian classical music traditions", "popularity": "High"},
            {"name": "folk", "description": "Traditional regional folk music", "popularity": "High"},
            {"name": "devotional", "description": "Spiritual and religious music", "popularity": "Very High"},
            {"name": "qawwali", "description": "Sufi devotional music", "popularity": "Medium"},
            {"name": "bhangra", "description": "Punjabi folk dance music", "popularity": "High"},
            {"name": "carnatic", "description": "South Indian classical music", "popularity": "Medium"},
            {"name": "hindustani", "description": "North Indian classical music", "popularity": "Medium"},
            {"name": "thumri", "description": "Semi-classical romantic music", "popularity": "Low"},
            {"name": "ghazal", "description": "Poetic form of music", "popularity": "Medium"},
            {"name": "bhajan", "description": "Devotional Hindu music", "popularity": "High"},
            {"name": "kirtan", "description": "Call-and-response devotional music", "popularity": "Medium"}
        ]
    }


@router.get("/supported-festivals")
async def get_supported_indian_festivals():
    """Get list of supported Indian festivals for music generation"""
    return {
        "success": True,
        "festivals": [
            {"name": "diwali", "season": "October-November", "type": "Hindu", "music_style": "Celebratory"},
            {"name": "holi", "season": "March", "type": "Hindu", "music_style": "Playful and energetic"},
            {"name": "eid", "season": "Variable", "type": "Islamic", "music_style": "Joyful and peaceful"},
            {"name": "christmas", "season": "December", "type": "Christian", "music_style": "Peaceful and celebratory"},
            {"name": "navratri", "season": "September-October", "type": "Hindu", "music_style": "Dance and devotional"},
            {"name": "durga_puja", "season": "September-October", "type": "Hindu", "music_style": "Devotional and festive"},
            {"name": "ganesh_chaturthi", "season": "August-September", "type": "Hindu", "music_style": "Devotional and rhythmic"},
            {"name": "karva_chauth", "season": "October-November", "type": "Hindu", "music_style": "Traditional and romantic"},
            {"name": "raksha_bandhan", "season": "August", "type": "Hindu", "music_style": "Family-oriented and warm"},
            {"name": "janmashtami", "season": "August-September", "type": "Hindu", "music_style": "Devotional and playful"},
            {"name": "onam", "season": "August-September", "type": "Hindu", "music_style": "Traditional Kerala style"},
            {"name": "pongal", "season": "January", "type": "Hindu", "music_style": "Harvest celebration"},
            {"name": "baisakhi", "season": "April", "type": "Sikh", "music_style": "Punjabi folk and bhangra"},
            {"name": "guru_nanak_jayanti", "season": "November", "type": "Sikh", "music_style": "Devotional Sikh music"}
        ],
        "cultural_sensitivity": "All music generated with appropriate cultural context and respect"
    }


@router.get("/regional-templates")
async def get_regional_music_templates():
    """Get available regional music templates"""
    return {
        "success": True,
        "regions": {
            "north_india": {
                "states": ["Punjab", "Haryana", "Uttar Pradesh", "Rajasthan", "Delhi"],
                "characteristics": ["Tabla", "Harmonium", "Dhol", "Flute"],
                "languages": ["Hindi", "Punjabi", "Urdu"]
            },
            "south_india": {
                "states": ["Tamil Nadu", "Karnataka", "Andhra Pradesh", "Kerala"],
                "characteristics": ["Mridangam", "Veena", "Flute", "Violin"],
                "languages": ["Tamil", "Telugu", "Kannada", "Malayalam"]
            },
            "west_india": {
                "states": ["Maharashtra", "Gujarat", "Goa"],
                "characteristics": ["Tabla", "Shehnai", "Sitar"],
                "languages": ["Marathi", "Gujarati", "Konkani"]
            },
            "east_india": {
                "states": ["West Bengal", "Odisha", "Assam"],
                "characteristics": ["Tabla", "Harmonium", "Esraj"],
                "languages": ["Bengali", "Odia", "Assamese"]
            },
            "central_india": {
                "states": ["Madhya Pradesh", "Chhattisgarh"],
                "characteristics": ["Folk instruments", "Tribal elements"],
                "languages": ["Hindi", "Regional dialects"]
            }
        }
    }


# Helper functions for cultural context
def _get_cultural_sensitivity_guidelines() -> List[str]:
    """Get cultural sensitivity guidelines"""
    return [
        "Respect religious and cultural sentiments",
        "Use appropriate language and terminology",
        "Consider regional variations and preferences", 
        "Maintain authenticity in musical elements",
        "Avoid stereotypes and generalizations",
        "Include diverse cultural perspectives",
        "Verify cultural accuracy with native speakers",
        "Adapt content based on audience feedback"
    ]