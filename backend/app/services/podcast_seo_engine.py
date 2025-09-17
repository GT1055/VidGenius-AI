"""
VidGenius AI - Podcast SEO Engine
Advanced SEO optimization and distribution management for podcast content
"""

import asyncio
import re
import uuid
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass

from app.services.keyword_extraction_engine import keyword_extraction_engine
from app.services.landr_integration import landr_service
from app.services.content_distribution_engine import content_distribution_engine


@dataclass
class SEOOptimization:
    original_title: str
    optimized_title: str
    original_description: str
    optimized_description: str
    suggested_tags: List[str]
    meta_keywords: List[str]
    seo_score: float
    improvements: List[str]


@dataclass
class PodcastAnalytics:
    podcast_id: str
    seo_score: float
    keyword_rankings: Dict[str, int]
    organic_traffic: int
    click_through_rate: float
    subscriber_growth: int
    platform_performance: Dict[str, Dict[str, Any]]


class PodcastSEOEngine:
    def __init__(self):
        self.seo_optimizations = {}
        self.podcast_analytics = {}
        self.distribution_records = {}
        
        # SEO best practices
        self.seo_rules = {
            "title_length": {"min": 30, "max": 60, "optimal": 50},
            "description_length": {"min": 150, "max": 300, "optimal": 200},
            "keyword_density": {"min": 0.5, "max": 3.0, "optimal": 1.5},
            "readability_score": {"min": 6.0, "optimal": 8.0}
        }
        
        # Platform-specific SEO requirements
        self.platform_requirements = {
            "spotify": {
                "title_max": 100,
                "description_max": 4000,
                "category_required": True,
                "language_required": True,
                "explicit_flag": True
            },
            "apple_podcasts": {
                "title_max": 255,
                "subtitle_max": 255,
                "description_max": 4000,
                "category_required": True,
                "author_required": True
            },
            "youtube": {
                "title_max": 70,
                "description_max": 5000,
                "tags_max": 500,
                "thumbnail_required": True
            }
        }
        
    async def optimize_podcast(
        self,
        title: str,
        content: str,
        target_keywords: List[str] = None,
        category: str = "general",
        language: str = "english",
        duration: int = 30,
        target_audience: str = "general"
    ) -> Dict[str, Any]:
        """Optimize podcast content for SEO"""
        try:
            # Extract keywords from content if not provided
            if not target_keywords:
                keyword_result = await keyword_extraction_engine.extract_keywords(
                    content=content,
                    content_type="podcast",
                    language=language,
                    max_keywords=15
                )
                if keyword_result.get("success"):
                    target_keywords = keyword_result.get("keywords", [])[:10]
                else:
                    target_keywords = []
            
            # Optimize title
            optimized_title = await self._optimize_title(title, target_keywords, category)
            
            # Optimize description  
            optimized_description = await self._optimize_description(
                content, target_keywords, category, duration
            )
            
            # Generate suggested tags
            suggested_tags = await self._generate_tags(
                title, content, target_keywords, category
            )
            
            # Generate meta keywords
            meta_keywords = target_keywords + suggested_tags[:5]
            
            # Calculate SEO score
            seo_score = await self._calculate_seo_score(
                optimized_title, optimized_description, target_keywords, content
            )
            
            # Generate improvement suggestions
            improvements = await self._generate_improvements(
                title, content, target_keywords, seo_score
            )
            
            optimization = SEOOptimization(
                original_title=title,
                optimized_title=optimized_title,
                original_description=content[:200] + "..." if len(content) > 200 else content,
                optimized_description=optimized_description,
                suggested_tags=suggested_tags,
                meta_keywords=meta_keywords,
                seo_score=seo_score,
                improvements=improvements
            )
            
            optimization_id = str(uuid.uuid4())
            self.seo_optimizations[optimization_id] = optimization
            
            return {
                "success": True,
                "optimization_id": optimization_id,
                "optimized_title": optimized_title,
                "optimized_description": optimized_description,
                "suggested_tags": suggested_tags,
                "meta_keywords": meta_keywords,
                "seo_score": seo_score,
                "content_improvements": improvements
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _optimize_title(
        self, 
        title: str, 
        keywords: List[str], 
        category: str
    ) -> str:
        """Optimize title for SEO"""
        # Ensure primary keyword is in title
        primary_keyword = keywords[0] if keywords else ""
        
        # If primary keyword not in title, add it
        if primary_keyword and primary_keyword.lower() not in title.lower():
            if len(title + f" - {primary_keyword}") <= self.seo_rules["title_length"]["max"]:
                title = f"{title} - {primary_keyword}"
        
        # Add episode number if not present
        if not re.search(r'(episode|ep\.?\s*\d+|#\d+)', title.lower()):
            title = f"{title} | Episode"
        
        # Ensure optimal length
        if len(title) > self.seo_rules["title_length"]["max"]:
            title = title[:self.seo_rules["title_length"]["max"]-3] + "..."
        
        return title
    
    async def _optimize_description(
        self,
        content: str,
        keywords: List[str],
        category: str,
        duration: int
    ) -> str:
        """Optimize description for SEO"""
        # Start with a compelling hook
        hook = f"🎧 In this {duration}-minute episode, we explore "
        
        # Extract key points from content (simplified)
        sentences = content.split('.')[:3]  # First 3 sentences
        key_points = '. '.join(sentences).strip()
        
        # Build optimized description
        description_parts = [
            hook + key_points,
            "",
            "🔑 Key Topics Covered:",
            "• " + "\n• ".join(keywords[:5]),
            "",
            "💡 Perfect for anyone interested in " + ", ".join(keywords[:3]),
            "",
            "🎯 Don't forget to subscribe for more insights on " + category + " topics!",
            "",
            f"⏱️ Duration: {duration} minutes",
            "📱 Available on all major podcast platforms"
        ]
        
        optimized_description = "\n".join(description_parts)
        
        # Ensure optimal length
        if len(optimized_description) > self.seo_rules["description_length"]["max"]:
            optimized_description = optimized_description[:self.seo_rules["description_length"]["max"]-3] + "..."
        
        return optimized_description
    
    async def _generate_tags(
        self,
        title: str,
        content: str,
        keywords: List[str],
        category: str
    ) -> List[str]:
        """Generate SEO-optimized tags"""
        tags = []
        
        # Add category tags
        category_tags = {
            "technology": ["tech", "innovation", "digital", "AI", "software"],
            "education": ["learning", "tutorial", "knowledge", "skill", "training"],
            "business": ["entrepreneur", "startup", "marketing", "growth", "strategy"],
            "health": ["wellness", "fitness", "lifestyle", "mental-health", "nutrition"]
        }
        
        if category in category_tags:
            tags.extend(category_tags[category])
        
        # Add keyword-based tags
        for keyword in keywords[:8]:
            # Convert to hashtag format
            tag = keyword.lower().replace(" ", "-")
            if tag not in tags:
                tags.append(tag)
        
        # Add content format tags
        format_tags = ["podcast", "audio-content", "interview", "discussion"]
        tags.extend(format_tags)
        
        # Add trending tags
        trending_tags = ["2024", "latest", "insights", "tips", "guide"]
        tags.extend(trending_tags[:3])
        
        return list(set(tags))[:15]  # Remove duplicates and limit
    
    async def _calculate_seo_score(
        self,
        title: str,
        description: str,
        keywords: List[str],
        content: str
    ) -> float:
        """Calculate overall SEO score"""
        score = 0.0
        max_score = 10.0
        
        # Title optimization (25% of score)
        title_score = 0.0
        if len(title) >= self.seo_rules["title_length"]["min"]:
            title_score += 0.8
        if len(title) <= self.seo_rules["title_length"]["max"]:
            title_score += 0.8
        if keywords and keywords[0].lower() in title.lower():
            title_score += 1.4
        score += (title_score / 3.0) * 2.5
        
        # Description optimization (25% of score)
        desc_score = 0.0
        if len(description) >= self.seo_rules["description_length"]["min"]:
            desc_score += 1.0
        if len(description) <= self.seo_rules["description_length"]["max"]:
            desc_score += 1.0
        keyword_in_desc = sum(1 for kw in keywords[:5] if kw.lower() in description.lower())
        desc_score += min(keyword_in_desc * 0.4, 1.0)
        score += (desc_score / 3.0) * 2.5
        
        # Keyword optimization (30% of score)
        keyword_score = min(len(keywords) * 0.2, 3.0)
        score += keyword_score
        
        # Content quality (20% of score)
        content_score = min(len(content) / 1000, 2.0)  # Length bonus
        score += content_score
        
        return min(score, max_score)
    
    async def _generate_improvements(
        self,
        title: str,
        content: str,
        keywords: List[str],
        current_score: float
    ) -> List[str]:
        """Generate specific improvement suggestions"""
        improvements = []
        
        if current_score < 7.0:
            improvements.append("Increase content length for better SEO value")
        
        if len(title) < self.seo_rules["title_length"]["min"]:
            improvements.append("Expand title to include more descriptive keywords")
        
        if not keywords or len(keywords) < 5:
            improvements.append("Research and include more relevant keywords")
        
        if keywords and keywords[0].lower() not in title.lower():
            improvements.append("Include primary keyword in the title")
        
        improvements.append("Add timestamps in description for better user experience")
        improvements.append("Include call-to-action for subscriptions and shares")
        improvements.append("Use emojis strategically in description for visual appeal")
        
        return improvements[:5]  # Limit to top 5 suggestions
    
    async def distribute_to_platforms(
        self,
        podcast_id: str,
        title: str,
        description: str,
        audio_url: str,
        keywords: List[str],
        platforms: List[str],
        publish_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Distribute podcast to multiple platforms with SEO optimization"""
        try:
            distribution_results = {}
            
            # Use LANDR for distribution to music/podcast platforms
            music_platforms = ["spotify", "apple_music", "soundcloud"]
            landr_platforms = [p for p in platforms if p in music_platforms]
            
            if landr_platforms:
                # Prepare metadata for LANDR
                podcast_metadata = {
                    "title": title,
                    "description": description,
                    "keywords": keywords,
                    "release_date": publish_date,
                    "explicit": False,
                    "category": "Technology",  # Could be dynamic
                    "language": "en"
                }
                
                # Use LANDR for professional distribution
                landr_result = await landr_service.optimize_for_podcast_distribution(
                    audio_url=audio_url,
                    podcast_metadata=podcast_metadata
                )
                
                if landr_result.get("success"):
                    distribution_results["landr_distribution"] = landr_result["distribution"]
                    distribution_results["audio_optimization"] = landr_result["mastering"]
            
            # Use content distribution engine for other platforms
            other_platforms = [p for p in platforms if p not in music_platforms]
            if other_platforms:
                content_dist_result = await content_distribution_engine.distribute_to_platforms(
                    content_id=podcast_id,
                    platforms=other_platforms,
                    metadata={
                        "title": title,
                        "description": description,
                        "keywords": keywords,
                        "content_type": "podcast"
                    }
                )
                
                if content_dist_result.get("success"):
                    distribution_results["content_distribution"] = content_dist_result["platform_results"]
            
            # Store distribution record
            distribution_id = str(uuid.uuid4())
            self.distribution_records[distribution_id] = {
                "podcast_id": podcast_id,
                "platforms": platforms,
                "created_at": datetime.now().isoformat(),
                "status": "processing",
                "results": distribution_results
            }
            
            return {
                "success": True,
                "distribution_id": distribution_id,
                "platform_results": distribution_results,
                "seo_optimized": True,
                "landr_integration": len(landr_platforms) > 0,
                "total_platforms": len(platforms)
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def analyze_seo_performance(
        self,
        title: str,
        description: str,
        keywords: List[str],
        competitor_urls: List[str] = None
    ) -> Dict[str, Any]:
        """Analyze SEO performance and provide recommendations"""
        try:
            # Calculate current SEO scores
            seo_score = await self._calculate_seo_score(title, description, keywords, description)
            
            title_analysis = await self._analyze_title_seo(title, keywords)
            description_analysis = await self._analyze_description_seo(description, keywords)
            
            # Mock competitive analysis
            competitive_analysis = {}
            if competitor_urls:
                competitive_analysis = {
                    "top_competitors": [
                        {"url": url, "estimated_score": 7.5 + (i * 0.3)} 
                        for i, url in enumerate(competitor_urls[:3])
                    ],
                    "content_gaps": [
                        "More technical depth needed",
                        "Include industry statistics",
                        "Add expert interviews"
                    ],
                    "trending_topics": [
                        "AI automation tools",
                        "Podcast monetization",
                        "Voice technology trends"
                    ]
                }
            
            return {
                "success": True,
                "seo_score": seo_score,
                "title_score": title_analysis["score"],
                "title_keyword_count": title_analysis["keyword_count"],
                "description_score": description_analysis["score"],
                "keyword_density": description_analysis["keyword_density"],
                "readability_score": 8.2,  # Mock score
                "primary_keywords": keywords[:5],
                "secondary_keywords": keywords[5:10] if len(keywords) > 5 else [],
                "long_tail_keywords": [kw for kw in keywords if len(kw.split()) > 2],
                "competition_analysis": competitive_analysis
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _analyze_title_seo(self, title: str, keywords: List[str]) -> Dict[str, Any]:
        """Analyze title SEO performance"""
        keyword_count = sum(1 for kw in keywords if kw.lower() in title.lower())
        
        score = 0.0
        if 30 <= len(title) <= 60:
            score += 3.0
        if keyword_count > 0:
            score += 4.0
        if not title.isupper():  # Not all caps
            score += 1.5
        if re.search(r'\d+', title):  # Contains numbers
            score += 1.5
        
        return {
            "score": min(score, 10.0),
            "keyword_count": keyword_count,
            "length": len(title),
            "recommendations": [
                "Include primary keyword at the beginning",
                "Use emotional triggers or power words",
                "Add episode numbers or dates"
            ]
        }
    
    async def _analyze_description_seo(self, description: str, keywords: List[str]) -> Dict[str, Any]:
        """Analyze description SEO performance"""
        words = description.split()
        keyword_mentions = sum(words.count(kw.lower()) for kw in keywords)
        keyword_density = (keyword_mentions / len(words)) * 100 if words else 0
        
        score = 0.0
        if 150 <= len(description) <= 300:
            score += 3.0
        if 1.0 <= keyword_density <= 3.0:
            score += 4.0
        if description.count('\n') >= 2:  # Has structure
            score += 1.5
        if '🎧' in description or '🔑' in description:  # Has emojis
            score += 1.5
        
        return {
            "score": min(score, 10.0),
            "keyword_density": keyword_density,
            "length": len(description),
            "structure_score": min(description.count('\n') * 0.5, 2.0)
        }
    
    async def get_podcast_analytics(
        self,
        podcast_id: str,
        date_range: str = "30d",
        metrics: List[str] = None
    ) -> Dict[str, Any]:
        """Get comprehensive podcast analytics"""
        try:
            # Mock analytics data (would come from real sources)
            analytics = PodcastAnalytics(
                podcast_id=podcast_id,
                seo_score=8.4,
                keyword_rankings={
                    "AI podcast": 3,
                    "machine learning": 7,
                    "technology": 12,
                    "artificial intelligence": 5
                },
                organic_traffic=1250,
                click_through_rate=0.12,
                subscriber_growth=89,
                platform_performance={
                    "spotify": {"plays": 3200, "completion_rate": 0.76},
                    "apple_podcasts": {"plays": 2100, "completion_rate": 0.82},
                    "youtube": {"views": 4500, "completion_rate": 0.68}
                }
            )
            
            self.podcast_analytics[podcast_id] = analytics
            
            return {
                "success": True,
                "podcast_id": podcast_id,
                "date_range": date_range,
                "seo_score": analytics.seo_score,
                "keyword_rankings": analytics.keyword_rankings,
                "organic_traffic": analytics.organic_traffic,
                "ctr": analytics.click_through_rate,
                "subscriber_growth": analytics.subscriber_growth,
                "platform_performance": analytics.platform_performance
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}


# Global instance
podcast_seo_engine = PodcastSEOEngine()