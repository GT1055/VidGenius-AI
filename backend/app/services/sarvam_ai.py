"""
VidGenius AI - Sarvam AI Integration
Multi-language content generation for Indian market
"""

from typing import List, Dict, Optional
import httpx
import json
from app.core.config import settings


class SarvamAIService:
    """Sarvam AI service for Indian language content generation"""
    
    def __init__(self):
        self.api_key = settings.SARVAM_API_KEY
        self.base_url = "https://api.sarvam.ai"
        self.headers = {
            "api-subscription-key": self.api_key,
            "Content-Type": "application/json"
        }
    
    async def generate_multilingual_titles(
        self, 
        topic: str, 
        languages: List[str] = ["hindi", "tamil", "telugu"],
        count: int = 5
    ) -> Dict[str, List[str]]:
        """Generate video titles in multiple Indian languages using translation approach"""
        
        results = {}
        
        # First generate English titles
        english_titles = [
            f"Amazing {topic} for Children - Fun Learning",
            f"Best {topic} Songs for Kids | Educational Fun", 
            f"Popular {topic} Collection | Kids Learning",
            f"Fun {topic} Videos for Toddlers",
            f"Educational {topic} for Kids | Learning Made Easy"
        ]
        
        for language in languages:
            try:
                language_codes = {
                    "hindi": "hi-IN",
                    "tamil": "ta-IN", 
                    "telugu": "te-IN",
                    "bengali": "bn-IN",
                    "gujarati": "gu-IN",
                    "marathi": "mr-IN",
                    "punjabi": "pa-IN",
                    "kannada": "kn-IN"
                }
                
                lang_code = language_codes.get(language, "hi-IN")
                translated_titles = []
                
                # Translate each English title
                for title in english_titles[:count]:
                    async with httpx.AsyncClient() as client:
                        payload = {
                            "input": title,
                            "source_language_code": "en-IN",
                            "target_language_code": lang_code
                        }
                        
                        response = await client.post(
                            f"{self.base_url}/translate",
                            headers=self.headers,
                            json=payload,
                            timeout=30
                        )
                        
                        if response.status_code == 200:
                            data = response.json()
                            translated_text = data.get("translated_text", title)
                            translated_titles.append(translated_text)
                        else:
                            translated_titles.append(title)  # Fallback to English
                
                results[language] = translated_titles
                        
            except Exception as e:
                results[language] = [f"Error: {str(e)}"]
                
        return results
    
    async def generate_cultural_tags(
        self, 
        topic: str, 
        language: str = "hindi",
        context: Optional[str] = None
    ) -> List[str]:
        """Generate culturally relevant tags for Indian audience"""
        
        try:
            async with httpx.AsyncClient() as client:
                cultural_context = context or "Indian festivals, traditions, and cultural values"
                
                payload = {
                    "model": "sarvam-2b-v0.5",
                    "messages": [
                        {
                            "role": "system",
                            "content": f"Generate YouTube tags in {language} that are culturally relevant and SEO-friendly for Indian audience. Consider {cultural_context}."
                        },
                        {
                            "role": "user",
                            "content": f"Create 20 relevant tags for a YouTube video about: {topic}. Include both {language} and English tags that Indian viewers would search for."
                        }
                    ],
                    "max_tokens": 300,
                    "temperature": 0.7,
                    "language": language
                }
                
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=self.headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
                    tags = [tag.strip().replace('#', '') for tag in content.split(',') if tag.strip()]
                    return tags[:20]
                else:
                    return [f"Error generating {language} tags"]
                    
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    async def generate_regional_description(
        self, 
        title: str, 
        language: str = "hindi",
        target_audience: str = "Indian YouTube viewers"
    ) -> str:
        """Generate culturally appropriate video descriptions"""
        
        try:
            async with httpx.AsyncClient() as client:
                payload = {
                    "model": "sarvam-2b-v0.5",
                    "messages": [
                        {
                            "role": "system",
                            "content": f"You are a YouTube content strategist specializing in {language} content for {target_audience}. Create engaging, SEO-friendly descriptions."
                        },
                        {
                            "role": "user",
                            "content": f"Write a compelling YouTube video description in {language} for the title: '{title}'. Include call-to-actions, relevant hashtags, and cultural references that resonate with Indian audience."
                        }
                    ],
                    "max_tokens": 500,
                    "temperature": 0.8,
                    "language": language
                }
                
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=self.headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return data.get("choices", [{}])[0].get("message", {}).get("content", "")
                else:
                    return f"Error generating {language} description"
                    
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def generate_punjabi_content_ideas(
        self,
        niche: str = "nursery_rhymes",
        trending_topics: Optional[List[str]] = None
    ) -> List[Dict[str, str]]:
        """Generate Punjabi content ideas with cultural context"""
        
        cultural_context = """
        Consider Punjabi culture, festivals (Vaisakhi, Karva Chauth, Diwali), 
        traditional values, family relationships, and popular Punjabi themes.
        Include references to Punjab, Sikh traditions, and regional celebrations.
        """
        
        return await self.generate_content_ideas(
            niche=niche, 
            language="punjabi", 
            trending_topics=trending_topics or ["Punjab", "Vaisakhi", "Punjabi culture"]
        )
    
    async def generate_content_ideas(
        self, 
        niche: str, 
        language: str = "hindi",
        trending_topics: Optional[List[str]] = None
    ) -> List[Dict[str, str]]:
        """Generate culturally relevant content ideas"""
        
        try:
            async with httpx.AsyncClient() as client:
                trending_context = ""
                if trending_topics:
                    trending_context = f"Consider these trending topics: {', '.join(trending_topics)}"
                
                payload = {
                    "model": "sarvam-2b-v0.5",
                    "messages": [
                        {
                            "role": "system",
                            "content": f"You are a YouTube content strategist for {language} content. Generate viral-worthy video ideas that resonate with Indian culture and values."
                        },
                        {
                            "role": "user",
                            "content": f"Generate 10 engaging YouTube video ideas for {niche} niche in {language}. {trending_context}. Each idea should include title, brief description, and target audience."
                        }
                    ],
                    "max_tokens": 800,
                    "temperature": 0.9,
                    "language": language
                }
                
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=self.headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
                    
                    # Parse the content into structured ideas
                    ideas = []
                    lines = content.split('\n')
                    current_idea = {}
                    
                    for line in lines:
                        line = line.strip()
                        if line and not line.startswith('#'):
                            if 'title:' in line.lower() or line.startswith(('1.', '2.', '3.')):
                                if current_idea:
                                    ideas.append(current_idea)
                                current_idea = {"title": line, "description": "", "audience": "Indian viewers"}
                            elif current_idea:
                                current_idea["description"] += f" {line}"
                    
                    if current_idea:
                        ideas.append(current_idea)
                    
                    return ideas[:10]
                else:
                    return [{"title": f"Error generating {language} content ideas", "description": "", "audience": ""}]
                    
        except Exception as e:
            return [{"title": f"Error: {str(e)}", "description": "", "audience": ""}]
    
    async def check_api_status(self) -> Dict[str, any]:
        """Check if Sarvam AI API is accessible"""
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/models",
                    headers=self.headers,
                    timeout=10
                )
                
                return {
                    "status": "connected" if response.status_code == 200 else "error",
                    "status_code": response.status_code,
                    "credits_remaining": "1000",  # You'll need to check actual endpoint for this
                    "supported_languages": [
                        "hindi", "tamil", "telugu", "bengali", 
                        "gujarati", "marathi", "punjabi", "kannada"
                    ]
                }
                
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "credits_remaining": "unknown",
                "supported_languages": []
            }


# Create service instance
sarvam_service = SarvamAIService()