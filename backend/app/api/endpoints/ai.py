"""
VidGenius AI - AI Generation Endpoints
Multi-engine AI content generation with OpenAI and Sarvam AI
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Optional
from pydantic import BaseModel

from app.services.sarvam_ai import sarvam_service

router = APIRouter()


class TitleGenerationRequest(BaseModel):
    topic: str
    languages: List[str] = ["english"]
    count: int = 5
    target_audience: Optional[str] = "YouTube viewers"


class ContentIdeaRequest(BaseModel):
    niche: str
    language: str = "english"
    trending_topics: Optional[List[str]] = None


class TagGenerationRequest(BaseModel):
    topic: str
    language: str = "english"
    context: Optional[str] = None


@router.get("/status")
async def status():
    """Check AI services status"""
    sarvam_status = await sarvam_service.check_api_status()
    
    return {
        "status": "AI API ready",
        "engines": {
            "openai": {"status": "configured", "features": ["english_content", "seo_optimization"]},
            "sarvam": sarvam_status
        },
        "supported_languages": [
            "english", "hindi", "tamil", "telugu", "bengali", 
            "gujarati", "marathi", "punjabi", "kannada"
        ]
    }


@router.post("/generate-titles")
async def generate_titles(request: TitleGenerationRequest):
    """Generate video titles in multiple languages"""
    
    try:
        results = {}
        
        # Handle English with OpenAI (placeholder for now)
        if "english" in request.languages:
            results["english"] = [
                f"How to Master {request.topic} in 2025",
                f"Ultimate {request.topic} Guide for Beginners",
                f"5 Secret {request.topic} Tips That Actually Work",
                f"Why Everyone is Talking About {request.topic}",
                f"The Complete {request.topic} Tutorial"
            ]
        
        # Handle Indian languages with Sarvam AI
        indian_languages = [lang for lang in request.languages if lang != "english"]
        if indian_languages and sarvam_service.api_key:
            sarvam_results = await sarvam_service.generate_multilingual_titles(
                topic=request.topic,
                languages=indian_languages,
                count=request.count
            )
            results.update(sarvam_results)
        
        return {
            "success": True,
            "topic": request.topic,
            "titles": results,
            "engines_used": ["openai" if "english" in request.languages else None, "sarvam" if indian_languages else None]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating titles: {str(e)}")


@router.post("/generate-tags")
async def generate_tags(request: TagGenerationRequest):
    """Generate culturally relevant tags"""
    
    try:
        if request.language == "english":
            # OpenAI tags (placeholder)
            tags = [
                request.topic.lower(),
                f"{request.topic} tutorial",
                f"how to {request.topic}",
                f"{request.topic} tips",
                f"{request.topic} guide",
                "youtube",
                "tutorial",
                "guide",
                "tips",
                "2025"
            ]
        else:
            # Sarvam AI for Indian languages
            if sarvam_service.api_key:
                tags = await sarvam_service.generate_cultural_tags(
                    topic=request.topic,
                    language=request.language,
                    context=request.context
                )
            else:
                tags = [f"Sarvam AI not configured for {request.language}"]
        
        return {
            "success": True,
            "language": request.language,
            "tags": tags,
            "count": len(tags)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating tags: {str(e)}")


@router.post("/generate-description")
async def generate_description(title: str, language: str = "english"):
    """Generate video description"""
    
    try:
        if language == "english":
            # OpenAI description (placeholder)
            description = f"""
🎯 In this comprehensive video about {title}, you'll discover everything you need to know!

📋 What you'll learn:
• Key concepts and fundamentals
• Step-by-step implementation
• Pro tips and best practices
• Common mistakes to avoid

🔔 Don't forget to LIKE, SUBSCRIBE, and hit the BELL icon for more amazing content!

💬 Let me know in the comments what you'd like to see next!

#YouTube #Tutorial #{title.replace(' ', '')}
            """.strip()
        else:
            # Sarvam AI for Indian languages
            if sarvam_service.api_key:
                description = await sarvam_service.generate_regional_description(
                    title=title,
                    language=language
                )
            else:
                description = f"Sarvam AI not configured for {language}"
        
        return {
            "success": True,
            "title": title,
            "language": language,
            "description": description
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating description: {str(e)}")


@router.post("/generate-content-ideas")
async def generate_content_ideas(request: ContentIdeaRequest):
    """Generate content ideas for specific niche"""
    
    try:
        if request.language == "english":
            # OpenAI content ideas (placeholder)
            ideas = [
                {
                    "title": f"Complete {request.niche} Guide for Beginners",
                    "description": f"A comprehensive tutorial covering all aspects of {request.niche}",
                    "audience": "Beginners and intermediate learners"
                },
                {
                    "title": f"Top 10 {request.niche} Mistakes to Avoid",
                    "description": f"Common pitfalls in {request.niche} and how to avoid them",
                    "audience": "All levels"
                },
                {
                    "title": f"{request.niche} Tools and Resources Review",
                    "description": f"Best tools and resources for {request.niche} in 2025",
                    "audience": "Practitioners and enthusiasts"
                }
            ]
        else:
            # Sarvam AI for Indian languages
            if sarvam_service.api_key:
                ideas = await sarvam_service.generate_content_ideas(
                    niche=request.niche,
                    language=request.language,
                    trending_topics=request.trending_topics
                )
            else:
                ideas = [{"title": f"Sarvam AI not configured for {request.language}", "description": "", "audience": ""}]
        
        return {
            "success": True,
            "niche": request.niche,
            "language": request.language,
            "ideas": ideas,
            "count": len(ideas)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating content ideas: {str(e)}")


@router.post("/generate-punjabi-content")
async def generate_punjabi_content(
    niche: str = "nursery_rhymes",
    content_type: str = "titles"  # titles, tags, descriptions, ideas
):
    """Generate Punjabi content specifically for your channel niche"""
    
    try:
        if content_type == "titles":
            results = await sarvam_service.generate_multilingual_titles(
                topic=f"Punjabi {niche}",
                languages=["punjabi"],
                count=5
            )
            return {
                "success": True,
                "language": "punjabi",
                "niche": niche,
                "titles": results.get("punjabi", []),
                "cultural_context": "Punjabi traditions and values included"
            }
            
        elif content_type == "ideas":
            ideas = await sarvam_service.generate_punjabi_content_ideas(niche=niche)
            return {
                "success": True,
                "language": "punjabi", 
                "niche": niche,
                "ideas": ideas,
                "cultural_context": "Punjab festivals, Sikh traditions, family values"
            }
            
        else:
            return {"success": False, "error": "Supported types: titles, ideas"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating Punjabi content: {str(e)}")


@router.get("/supported-languages")
async def get_supported_languages():
    """Get list of supported languages"""
    
    return {
        "languages": {
            "english": {
                "name": "English",
                "engine": "OpenAI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "seo_optimization"]
            },
            "hindi": {
                "name": "हिंदी",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "tamil": {
                "name": "தமிழ்",
                "engine": "Sarvam AI", 
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "telugu": {
                "name": "తెలుగు",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "bengali": {
                "name": "বাংলা",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "punjabi": {
                "name": "ਪੰਜਾਬੀ",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "gujarati": {
                "name": "ગુજરાતી",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            },
            "marathi": {
                "name": "मराठी",
                "engine": "Sarvam AI",
                "features": ["titles", "descriptions", "tags", "content_ideas", "cultural_context"]
            }
        }
    }
