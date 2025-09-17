"""
VidGenius AI - Indian Cultural Music Engine
AI Music Generation for Indian Regional Content & Festivals
"""

import asyncio
import httpx
from typing import Dict, List, Optional, Any
from enum import Enum
from datetime import datetime
from app.services.suno_ai import suno_service, MusicGenre, MusicMood
from app.services.sarvam_ai import sarvam_service


class IndianGenre(Enum):
    BOLLYWOOD = "bollywood"
    CLASSICAL = "classical"
    FOLK = "folk"
    DEVOTIONAL = "devotional"
    PUNJABI_BHANGRA = "punjabi_bhangra"
    TAMIL_KUTHU = "tamil_kuthu"
    BENGALI_RABINDRA = "bengali_rabindra"
    GUJARATI_GARBA = "gujarati_garba"
    RAJASTHANI_FOLK = "rajasthani_folk"
    SOUTH_INDIAN = "south_indian"
    SUFI = "sufi"
    QAWWALI = "qawwali"


class IndianFestival(Enum):
    DIWALI = "diwali"
    HOLI = "holi"
    EID = "eid"
    DURGA_PUJA = "durga_puja"
    GANESH_CHATURTHI = "ganesh_chaturthi"
    NAVRATRI = "navratri"
    KARVA_CHAUTH = "karva_chauth"
    DUSSEHRA = "dussehra"
    RAKSHA_BANDHAN = "raksha_bandhan"
    VAISAKHI = "vaisakhi"
    ONAM = "onam"
    PONGAL = "pongal"
    CHRISTMAS = "christmas"
    NEW_YEAR = "new_year"


class IndianLanguage(Enum):
    HINDI = "hindi"
    TAMIL = "tamil" 
    TELUGU = "telugu"
    BENGALI = "bengali"
    GUJARATI = "gujarati"
    MARATHI = "marathi"
    PUNJABI = "punjabi"
    KANNADA = "kannada"
    MALAYALAM = "malayalam"
    URDU = "urdu"


class IndianMusicEngine:
    """Advanced Indian cultural music generation and optimization"""
    
    def __init__(self):
        self.regional_templates = self._initialize_regional_templates()
        self.festival_music_data = self._initialize_festival_data()
        self.cultural_context = self._initialize_cultural_context()
        
    def _initialize_regional_templates(self) -> Dict[str, Any]:
        """Initialize region-specific music templates"""
        return {
            "punjabi": {
                "genres": [IndianGenre.PUNJABI_BHANGRA, IndianGenre.FOLK],
                "instruments": ["dhol", "tumbi", "algoza", "tabla"],
                "rhythms": ["bhangra_beat", "giddha_rhythm", "punjabi_tappa"],
                "cultural_elements": ["rural_life", "harvest", "celebration", "family"],
                "language_style": "energetic, celebratory, rural"
            },
            "tamil": {
                "genres": [IndianGenre.TAMIL_KUTHU, IndianGenre.CLASSICAL, IndianGenre.FOLK],
                "instruments": ["nadaswaram", "thavil", "veena", "mridangam"],
                "rhythms": ["kuthu_beat", "carnatic_rhythm", "folk_rhythm"],
                "cultural_elements": ["temple", "classical_dance", "literature", "tradition"],
                "language_style": "poetic, traditional, expressive"
            },
            "bengali": {
                "genres": [IndianGenre.BENGALI_RABINDRA, IndianGenre.FOLK, IndianGenre.DEVOTIONAL],
                "instruments": ["harmonium", "tabla", "esraj", "dotara"],
                "rhythms": ["rabindra_sangeet", "baul_rhythm", "folk_beat"],
                "cultural_elements": ["literature", "art", "spirituality", "nature"],
                "language_style": "intellectual, artistic, spiritual"
            },
            "gujarati": {
                "genres": [IndianGenre.GUJARATI_GARBA, IndianGenre.FOLK, IndianGenre.DEVOTIONAL],
                "instruments": ["dhol", "manjira", "harmonium", "tabla"],
                "rhythms": ["garba_beat", "dandiya_rhythm", "bhajan_rhythm"],
                "cultural_elements": ["dance", "business", "festivals", "community"],
                "language_style": "rhythmic, festive, devotional"
            },
            "hindi": {
                "genres": [IndianGenre.BOLLYWOOD, IndianGenre.CLASSICAL, IndianGenre.FOLK],
                "instruments": ["sitar", "tabla", "harmonium", "violin"],
                "rhythms": ["bollywood_beat", "classical_taal", "folk_rhythm"],
                "cultural_elements": ["movies", "romance", "family", "tradition"],
                "language_style": "versatile, melodic, emotional"
            }
        }
    
    def _initialize_festival_data(self) -> Dict[str, Any]:
        """Initialize festival-specific music data"""
        return {
            "diwali": {
                "mood": "celebratory",
                "themes": ["lights", "prosperity", "homecoming", "joy"],
                "traditional_instruments": ["tabla", "harmonium", "dhol"],
                "music_style": "upbeat devotional",
                "cultural_significance": "Festival of lights, prosperity, good over evil"
            },
            "holi": {
                "mood": "playful",
                "themes": ["colors", "spring", "friendship", "fun"],
                "traditional_instruments": ["dhol", "nagada", "manjira"],
                "music_style": "energetic folk",
                "cultural_significance": "Festival of colors, spring celebration"
            },
            "navratri": {
                "mood": "devotional_energetic",
                "themes": ["goddess", "dance", "devotion", "victory"],
                "traditional_instruments": ["dhol", "manjira", "harmonium"],
                "music_style": "garba_dandiya",
                "cultural_significance": "Nine nights of goddess worship, dance"
            },
            "eid": {
                "mood": "peaceful_joyful",
                "themes": ["gratitude", "community", "sharing", "peace"],
                "traditional_instruments": ["tabla", "harmonium", "qawwali_instruments"],
                "music_style": "sufi_qawwali",
                "cultural_significance": "Islamic celebration, community gathering"
            },
            "durga_puja": {
                "mood": "powerful_devotional",
                "themes": ["goddess_power", "victory", "community", "tradition"],
                "traditional_instruments": ["dhak", "dhol", "shanai", "tabla"],
                "music_style": "bengali_devotional",
                "cultural_significance": "Bengali goddess festival, cultural celebration"
            }
        }
    
    def _initialize_cultural_context(self) -> Dict[str, Any]:
        """Initialize cultural context for different content types"""
        return {
            "kids_content": {
                "preferred_genres": [IndianGenre.FOLK, IndianGenre.DEVOTIONAL],
                "themes": ["learning", "moral_stories", "animals", "nature"],
                "instruments": ["harmonium", "tabla", "flute"],
                "language_approach": "simple, educational, fun"
            },
            "devotional_content": {
                "preferred_genres": [IndianGenre.DEVOTIONAL, IndianGenre.CLASSICAL],
                "themes": ["spirituality", "peace", "devotion", "tradition"],
                "instruments": ["sitar", "tabla", "harmonium", "flute"],
                "language_approach": "respectful, traditional, spiritual"
            },
            "wedding_content": {
                "preferred_genres": [IndianGenre.FOLK, IndianGenre.BOLLYWOOD],
                "themes": ["celebration", "family", "tradition", "love"],
                "instruments": ["shehnai", "dhol", "tabla", "harmonium"],
                "language_approach": "celebratory, traditional, emotional"
            },
            "cooking_content": {
                "preferred_genres": [IndianGenre.FOLK, IndianGenre.CLASSICAL],
                "themes": ["tradition", "home", "culture", "family"],
                "instruments": ["flute", "sitar", "tabla"],
                "language_approach": "warm, traditional, homely"
            }
        }
    
    async def generate_regional_background_music(
        self,
        content_type: str,
        language: IndianLanguage,
        region: str = "north_india",
        festival: Optional[IndianFestival] = None,
        duration: int = 60
    ) -> Dict[str, Any]:
        """Generate culturally appropriate background music for regional content"""
        
        try:
            # Get regional template
            regional_data = self.regional_templates.get(language.value, self.regional_templates["hindi"])
            
            # Get festival context if provided
            festival_context = ""
            if festival:
                festival_data = self.festival_music_data.get(festival.value, {})
                festival_context = f"Festival: {festival.value}, Mood: {festival_data.get('mood', 'celebratory')}"
            
            # Get content context
            content_context = self.cultural_context.get(content_type, self.cultural_context["kids_content"])
            
            # Create culturally-aware prompt
            cultural_prompt = f"""
            Create traditional Indian {language.value} background music for {content_type}.
            
            Regional Style: {region}
            Traditional Instruments: {', '.join(regional_data['instruments'])}
            Cultural Elements: {', '.join(regional_data['cultural_elements'])}
            Content Themes: {', '.join(content_context['themes'])}
            {festival_context}
            
            Requirements:
            - Authentic {language.value} musical style
            - Suitable for YouTube background use
            - Cultural sensitivity and respect
            - Non-intrusive but engaging
            - Duration: {duration} seconds
            
            Style: Traditional Indian music with modern production quality
            """
            
            # Generate music using Suno AI with cultural context
            result = await suno_service.generate_background_music(
                prompt=cultural_prompt.strip(),
                genre=MusicGenre.ACOUSTIC,  # Base genre, culturally enhanced
                mood=self._get_cultural_mood(festival, content_type),
                duration=self._get_duration_enum(duration),
                instrumental=True
            )
            
            if result.get("success"):
                # Enhance with cultural metadata
                result["cultural_metadata"] = {
                    "language": language.value,
                    "region": region,
                    "festival": festival.value if festival else None,
                    "traditional_instruments": regional_data['instruments'],
                    "cultural_elements": regional_data['cultural_elements'],
                    "content_type": content_type,
                    "cultural_authenticity_score": 85  # Simulated score
                }
                
                result["usage_guidelines"] = self._get_cultural_usage_guidelines(
                    language, content_type, festival
                )
                
                return result
            else:
                return result
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Regional music generation error: {str(e)}"
            }
    
    async def generate_festival_music(
        self,
        festival: IndianFestival,
        language: IndianLanguage = IndianLanguage.HINDI,
        music_purpose: str = "background",
        duration: int = 90
    ) -> Dict[str, Any]:
        """Generate festival-specific music"""
        
        try:
            festival_data = self.festival_music_data.get(festival.value, {})
            
            festival_prompt = f"""
            Create authentic Indian festival music for {festival.value}.
            
            Cultural Context: {festival_data.get('cultural_significance', '')}
            Festival Themes: {', '.join(festival_data.get('themes', []))}
            Traditional Instruments: {', '.join(festival_data.get('traditional_instruments', []))}
            Music Style: {festival_data.get('music_style', 'traditional')}
            Language: {language.value}
            Purpose: {music_purpose}
            
            Requirements:
            - Authentic festival atmosphere
            - Culturally appropriate and respectful
            - Suitable for {music_purpose} use
            - Traditional yet modern production
            - Duration: {duration} seconds
            
            Create music that captures the true spirit of {festival.value} celebration.
            """
            
            result = await suno_service.generate_background_music(
                prompt=festival_prompt.strip(),
                genre=self._get_festival_genre(festival),
                mood=self._get_festival_mood(festival),
                duration=self._get_duration_enum(duration),
                instrumental=True
            )
            
            if result.get("success"):
                result["festival_metadata"] = {
                    "festival": festival.value,
                    "language": language.value,
                    "cultural_themes": festival_data.get('themes', []),
                    "traditional_instruments": festival_data.get('traditional_instruments', []),
                    "cultural_significance": festival_data.get('cultural_significance', ''),
                    "best_use_period": self._get_festival_period(festival)
                }
                
                return result
            else:
                return result
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Festival music generation error: {str(e)}"
            }
    
    async def generate_multilingual_lyrics(
        self,
        topic: str,
        language: IndianLanguage,
        content_type: str = "kids_content",
        rhyme_scheme: str = "AABA"
    ) -> Dict[str, Any]:
        """Generate lyrics in Indian languages using Sarvam AI"""
        
        try:
            # Get cultural context
            cultural_data = self.regional_templates.get(language.value, {})
            content_context = self.cultural_context.get(content_type, {})
            
            # Create culturally aware lyrics prompt
            lyrics_prompt = f"""
            Write {language.value} lyrics for {content_type} about: {topic}
            
            Cultural Style: {cultural_data.get('language_style', 'traditional')}
            Content Themes: {', '.join(content_context.get('themes', []))}
            Rhyme Scheme: {rhyme_scheme}
            Language: {language.value}
            
            Requirements:
            - Authentic {language.value} language use
            - Culturally appropriate content
            - Suitable for {content_type}
            - Easy to sing/remember
            - 4-6 lines per verse, 2-3 verses
            
            Create meaningful, culturally resonant lyrics.
            """
            
            # Use Sarvam AI for multilingual lyrics
            lyrics_result = await sarvam_service.generate_multilingual_titles(
                topic=lyrics_prompt,
                languages=[language.value],
                count=1
            )
            
            if lyrics_result.get(language.value):
                return {
                    "success": True,
                    "lyrics": {
                        "language": language.value,
                        "content": lyrics_result[language.value][0] if lyrics_result[language.value] else "",
                        "topic": topic,
                        "content_type": content_type,
                        "rhyme_scheme": rhyme_scheme,
                        "cultural_elements": cultural_data.get('cultural_elements', []),
                        "pronunciation_guide": f"Best pronounced in {language.value} accent",
                        "usage_tips": [
                            f"Perfect for {language.value} speaking audience",
                            f"Culturally appropriate for {content_type}",
                            "Can be adapted for singing or speaking",
                            "Suitable for educational and entertainment use"
                        ]
                    }
                }
            else:
                return {
                    "success": False,
                    "error": f"Failed to generate {language.value} lyrics"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Multilingual lyrics generation error: {str(e)}"
            }
    
    async def analyze_cultural_suitability(
        self,
        content_title: str,
        content_description: str,
        target_language: IndianLanguage,
        content_category: str
    ) -> Dict[str, Any]:
        """Analyze content for cultural music suitability"""
        
        try:
            # Analyze content for cultural elements
            cultural_analysis = {
                "language": target_language.value,
                "content_category": content_category,
                "cultural_relevance_score": 0,
                "recommended_genres": [],
                "festival_connections": [],
                "regional_preferences": [],
                "cultural_sensitivity_notes": []
            }
            
            content_text = f"{content_title} {content_description}".lower()
            
            # Check for festival connections
            for festival in IndianFestival:
                if festival.value in content_text:
                    cultural_analysis["festival_connections"].append(festival.value)
                    cultural_analysis["cultural_relevance_score"] += 20
            
            # Check for regional elements
            regional_data = self.regional_templates.get(target_language.value, {})
            for element in regional_data.get('cultural_elements', []):
                if element in content_text:
                    cultural_analysis["cultural_relevance_score"] += 10
            
            # Recommend genres based on content
            if "kids" in content_text or "children" in content_text:
                cultural_analysis["recommended_genres"] = [
                    IndianGenre.FOLK.value, 
                    IndianGenre.DEVOTIONAL.value
                ]
            elif "wedding" in content_text or "marriage" in content_text:
                cultural_analysis["recommended_genres"] = [
                    IndianGenre.BOLLYWOOD.value, 
                    IndianGenre.FOLK.value
                ]
            elif "devotional" in content_text or "prayer" in content_text:
                cultural_analysis["recommended_genres"] = [
                    IndianGenre.DEVOTIONAL.value, 
                    IndianGenre.CLASSICAL.value
                ]
            else:
                cultural_analysis["recommended_genres"] = [
                    IndianGenre.FOLK.value, 
                    IndianGenre.BOLLYWOOD.value
                ]
            
            # Regional preferences
            cultural_analysis["regional_preferences"] = regional_data.get('instruments', [])
            
            # Cultural sensitivity notes
            cultural_analysis["cultural_sensitivity_notes"] = [
                f"Ensure respectful representation of {target_language.value} culture",
                "Use traditional instruments appropriately",
                "Consider regional variations within language",
                "Respect religious and cultural sentiments"
            ]
            
            return {
                "success": True,
                "cultural_analysis": cultural_analysis,
                "recommendations": self._get_cultural_recommendations(cultural_analysis)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Cultural analysis error: {str(e)}"
            }
    
    def _get_cultural_mood(self, festival: Optional[IndianFestival], content_type: str) -> MusicMood:
        """Get appropriate mood for cultural content"""
        if festival:
            festival_data = self.festival_music_data.get(festival.value, {})
            mood_mapping = {
                "celebratory": MusicMood.HAPPY,
                "devotional_energetic": MusicMood.EPIC,
                "peaceful_joyful": MusicMood.PEACEFUL,
                "powerful_devotional": MusicMood.EPIC,
                "playful": MusicMood.HAPPY
            }
            return mood_mapping.get(festival_data.get("mood", "celebratory"), MusicMood.HAPPY)
        
        content_moods = {
            "kids_content": MusicMood.HAPPY,
            "devotional_content": MusicMood.PEACEFUL,
            "wedding_content": MusicMood.HAPPY,
            "cooking_content": MusicMood.CALM
        }
        return content_moods.get(content_type, MusicMood.CALM)
    
    def _get_duration_enum(self, duration: int):
        """Convert duration to enum"""
        from app.services.suno_ai import MusicDuration
        if duration <= 30:
            return MusicDuration.SHORT
        elif duration <= 60:
            return MusicDuration.MEDIUM
        elif duration <= 120:
            return MusicDuration.LONG
        else:
            return MusicDuration.EXTENDED
    
    def _get_festival_genre(self, festival: IndianFestival) -> MusicGenre:
        """Get appropriate genre for festival"""
        festival_genres = {
            IndianFestival.DIWALI: MusicGenre.UPBEAT,
            IndianFestival.HOLI: MusicGenre.ENERGETIC,
            IndianFestival.NAVRATRI: MusicGenre.ENERGETIC,
            IndianFestival.EID: MusicGenre.PEACEFUL,
            IndianFestival.DURGA_PUJA: MusicGenre.DRAMATIC
        }
        return festival_genres.get(festival, MusicGenre.UPBEAT)
    
    def _get_festival_mood(self, festival: IndianFestival) -> MusicMood:
        """Get appropriate mood for festival"""
        festival_moods = {
            IndianFestival.DIWALI: MusicMood.HAPPY,
            IndianFestival.HOLI: MusicMood.EXCITING,
            IndianFestival.NAVRATRI: MusicMood.ENERGETIC,
            IndianFestival.EID: MusicMood.PEACEFUL,
            IndianFestival.DURGA_PUJA: MusicMood.EPIC
        }
        return festival_moods.get(festival, MusicMood.HAPPY)
    
    def _get_festival_period(self, festival: IndianFestival) -> str:
        """Get best usage period for festival music"""
        festival_periods = {
            IndianFestival.DIWALI: "October-November",
            IndianFestival.HOLI: "March",
            IndianFestival.NAVRATRI: "September-October",
            IndianFestival.EID: "Variable (Lunar calendar)",
            IndianFestival.DURGA_PUJA: "September-October"
        }
        return festival_periods.get(festival, "Year-round")
    
    def _get_cultural_usage_guidelines(
        self, 
        language: IndianLanguage, 
        content_type: str, 
        festival: Optional[IndianFestival]
    ) -> List[str]:
        """Get cultural usage guidelines"""
        
        guidelines = [
            f"Ensure respectful representation of {language.value} culture",
            f"Perfect for {content_type} targeting {language.value} audience",
            "Use traditional instruments authentically",
            "Consider regional variations and dialects"
        ]
        
        if festival:
            guidelines.extend([
                f"Ideal for {festival.value} season content",
                "Respect religious and cultural sentiments",
                "Can be used for educational content about festivals"
            ])
        
        return guidelines
    
    def _get_cultural_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Get cultural music recommendations based on analysis"""
        
        score = analysis["cultural_relevance_score"]
        recommendations = []
        
        if score >= 50:
            recommendations.append("🎯 High cultural relevance - perfect for regional music")
        elif score >= 30:
            recommendations.append("⭐ Moderate cultural relevance - suitable for Indian music")
        else:
            recommendations.append("💡 Consider adding cultural elements for better connection")
        
        recommendations.extend([
            f"🎵 Recommended genres: {', '.join(analysis['recommended_genres'])}",
            f"🎻 Traditional instruments: {', '.join(analysis['regional_preferences'][:3])}",
            "📝 Follow cultural sensitivity guidelines"
        ])
        
        if analysis["festival_connections"]:
            recommendations.append(
                f"🎊 Festival connections detected: {', '.join(analysis['festival_connections'])}"
            )
        
        return recommendations
    
    async def get_service_status(self) -> Dict[str, Any]:
        """Get Indian music engine service status"""
        
        return {
            "service": "Indian Cultural Music Engine",
            "status": "active",
            "features": [
                "Regional music generation",
                "Festival-specific music",
                "Multilingual lyrics generation", 
                "Cultural suitability analysis",
                "Traditional instrument integration",
                "Regional style adaptation"
            ],
            "supported_languages": [lang.value for lang in IndianLanguage],
            "supported_genres": [genre.value for genre in IndianGenre],
            "supported_festivals": [festival.value for festival in IndianFestival],
            "cultural_regions": ["north_india", "south_india", "west_india", "east_india"],
            "integration_status": {
                "suno_ai": True,
                "sarvam_ai": True,
                "cultural_database": True
            },
            "cost_structure": {
                "regional_music_generation": "$0.003 per song",
                "festival_music": "$0.003 per song", 
                "multilingual_lyrics": "Included with music",
                "cultural_analysis": "Free"
            }
        }


# Create service instance
indian_music_engine = IndianMusicEngine()