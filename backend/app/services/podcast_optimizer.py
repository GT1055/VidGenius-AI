"""
VidGenius AI - Podcast Optimization Engine
Comprehensive podcast SEO, distribution, and growth optimization
"""

import asyncio
import httpx
from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime, timedelta
from enum import Enum
import json
import math
import re
from dataclasses import dataclass

from app.core.config import settings
from app.services.sarvam_ai import sarvam_service
from app.services.youtube_data_api import youtube_data_api

class PodcastType(Enum):
    INTERVIEW = "interview"
    SOLO_COMMENTARY = "solo_commentary"
    PANEL_DISCUSSION = "panel_discussion"
    EDUCATIONAL = "educational"
    STORYTELLING = "storytelling"
    NEWS_ANALYSIS = "news_analysis"
    BUSINESS = "business"
    LIFESTYLE = "lifestyle"
    COMEDY = "comedy"
    TRUE_CRIME = "true_crime"

class PodcastPlatform(Enum):
    SPOTIFY = "spotify"
    APPLE_PODCASTS = "apple_podcasts"
    GOOGLE_PODCASTS = "google_podcasts"
    YOUTUBE = "youtube"
    ANCHOR = "anchor"
    STITCHER = "stitcher"
    OVERCAST = "overcast"
    POCKET_CASTS = "pocket_casts"

class OptimizationGoal(Enum):
    DISCOVERY = "discovery"          # Focus on searchability and SEO
    ENGAGEMENT = "engagement"        # Focus on listener retention
    MONETIZATION = "monetization"    # Focus on revenue optimization
    GROWTH = "growth"               # Focus on subscriber/audience growth
    BRAND_BUILDING = "brand_building"  # Focus on authority and reputation

@dataclass
class PodcastEpisode:
    title: str
    description: str
    duration_minutes: int
    topics: List[str]
    guests: Optional[List[str]] = None
    keywords: Optional[List[str]] = None
    transcript: Optional[str] = None
    publish_date: Optional[datetime] = None

class PodcastOptimizer:
    """Comprehensive podcast optimization and growth engine"""
    
    def __init__(self):
        self.platform_specs = self._initialize_platform_specs()
        self.seo_factors = self._initialize_seo_factors()
        self.content_strategies = self._initialize_content_strategies()
        
    def _initialize_platform_specs(self) -> Dict[str, Any]:
        """Initialize platform-specific requirements and best practices"""
        return {
            "spotify": {
                "title_max_chars": 200,
                "description_max_chars": 4000,
                "optimal_episode_length": "20-60 minutes",
                "key_features": ["custom_playlists", "discovery_weekly", "podcast_ads"],
                "algorithm_factors": ["completion_rate", "saves", "shares", "follows"],
                "best_practices": [
                    "Upload consistent cover art",
                    "Use detailed episode descriptions",
                    "Leverage Spotify's playlist features",
                    "Engage with Spotify's creator tools"
                ]
            },
            "apple_podcasts": {
                "title_max_chars": 255,
                "description_max_chars": 4000,
                "optimal_episode_length": "15-45 minutes",
                "key_features": ["editorial_curation", "category_rankings", "reviews"],
                "algorithm_factors": ["subscriptions", "downloads", "reviews", "completion"],
                "best_practices": [
                    "Optimize for Apple's editorial team",
                    "Encourage listener reviews",
                    "Use clear category selection",
                    "Maintain consistent publishing schedule"
                ]
            },
            "youtube": {
                "title_max_chars": 100,
                "description_max_chars": 5000,
                "optimal_episode_length": "8-25 minutes for podcasts",
                "key_features": ["video_podcasts", "live_streaming", "community_posts"],
                "algorithm_factors": ["watch_time", "engagement", "ctr", "session_duration"],
                "best_practices": [
                    "Create engaging video elements",
                    "Use compelling thumbnails",
                    "Optimize for YouTube search",
                    "Leverage community features"
                ]
            },
            "google_podcasts": {
                "title_max_chars": 200,
                "description_max_chars": 4000,
                "optimal_episode_length": "20-50 minutes",
                "key_features": ["google_search_integration", "assistant_integration"],
                "algorithm_factors": ["search_relevance", "user_engagement", "completion"],
                "best_practices": [
                    "Optimize for Google Search",
                    "Use structured data markup",
                    "Focus on searchable content",
                    "Leverage voice search optimization"
                ]
            }
        }
    
    def _initialize_seo_factors(self) -> Dict[str, Any]:
        """Initialize podcast SEO optimization factors"""
        return {
            "title_optimization": {
                "keyword_placement": "Include primary keyword in first 60 characters",
                "emotional_triggers": ["How to", "Secret", "Ultimate Guide", "Insider"],
                "number_usage": "Numbers and lists perform 40% better",
                "curiosity_gaps": "Create intrigue without clickbait",
                "brand_consistency": "Include show name for brand recognition"
            },
            "description_seo": {
                "keyword_density": "1-2% primary keyword density optimal",
                "semantic_keywords": "Include related terms and synonyms",
                "call_to_action": "Include clear CTAs for engagement",
                "timestamps": "Add timestamps for long episodes",
                "guest_mentions": "Tag guests and relevant handles"
            },
            "content_seo": {
                "topic_authority": "Focus on niche expertise",
                "trending_topics": "Incorporate timely, relevant discussions",
                "evergreen_content": "Balance trending with evergreen topics",
                "search_intent": "Align content with listener search intent",
                "question_answering": "Address common listener questions"
            }
        }
    
    def _initialize_content_strategies(self) -> Dict[str, Any]:
        """Initialize content strategy frameworks"""
        return {
            "interview_format": {
                "pre_interview": ["Research guest background", "Prepare unique questions", "Set clear objectives"],
                "during_interview": ["Ask follow-up questions", "Create quotable moments", "Maintain energy"],
                "post_interview": ["Create highlight clips", "Thank guest publicly", "Schedule follow-ups"]
            },
            "solo_format": {
                "structure": ["Hook intro", "Main content blocks", "Clear takeaways", "CTA outro"],
                "engagement": ["Personal stories", "Direct audience questions", "Interactive elements"],
                "value_delivery": ["Actionable insights", "Concrete examples", "Resource sharing"]
            },
            "monetization": {
                "sponsor_integration": ["Native ad placement", "Host-read ads", "Product mentions"],
                "premium_content": ["Bonus episodes", "Early access", "Exclusive interviews"],
                "merchandising": ["Branded products", "Course creation", "Book deals"],
                "live_events": ["Live recordings", "Meet & greets", "Workshop hosting"]
            }
        }
    
    async def optimize_podcast_episode(
        self,
        episode: PodcastEpisode,
        podcast_type: PodcastType,
        target_platforms: List[PodcastPlatform],
        optimization_goal: OptimizationGoal = OptimizationGoal.GROWTH
    ) -> Dict[str, Any]:
        """Optimize a podcast episode for maximum impact across platforms"""
        
        try:
            optimization_result = {
                "original_episode": {
                    "title": episode.title,
                    "description": episode.description,
                    "duration": f"{episode.duration_minutes} minutes",
                    "topics": episode.topics
                },
                "optimized_versions": {},
                "content_suggestions": {},
                "seo_analysis": {},
                "distribution_strategy": {},
                "performance_predictions": {}
            }
            
            # Generate platform-optimized versions
            for platform in target_platforms:
                platform_optimization = await self._optimize_for_platform(
                    episode, platform, podcast_type, optimization_goal
                )
                optimization_result["optimized_versions"][platform.value] = platform_optimization
            
            # Content enhancement suggestions
            content_suggestions = await self._generate_content_suggestions(
                episode, podcast_type, optimization_goal
            )
            optimization_result["content_suggestions"] = content_suggestions
            
            # SEO analysis and improvements
            seo_analysis = await self._analyze_podcast_seo(episode, target_platforms)
            optimization_result["seo_analysis"] = seo_analysis
            
            # Distribution strategy
            distribution_strategy = self._create_distribution_strategy(
                episode, target_platforms, podcast_type
            )
            optimization_result["distribution_strategy"] = distribution_strategy
            
            # Performance predictions
            predictions = self._predict_episode_performance(
                episode, podcast_type, optimization_goal, target_platforms
            )
            optimization_result["performance_predictions"] = predictions
            
            return optimization_result
            
        except Exception as e:
            return {"error": f"Podcast optimization error: {str(e)}"}
    
    async def _optimize_for_platform(
        self,
        episode: PodcastEpisode,
        platform: PodcastPlatform,
        podcast_type: PodcastType,
        goal: OptimizationGoal
    ) -> Dict[str, Any]:
        """Optimize episode for specific platform"""
        
        platform_key = platform.value
        platform_specs = self.platform_specs[platform_key]
        
        # Title optimization
        optimized_title = await self._optimize_title_for_platform(
            episode.title, platform_specs, podcast_type, goal
        )
        
        # Description optimization  
        optimized_description = await self._optimize_description_for_platform(
            episode.description, platform_specs, episode.topics, goal
        )
        
        # Platform-specific enhancements
        platform_enhancements = self._get_platform_enhancements(
            episode, platform_key, podcast_type
        )
        
        return {
            "platform": platform_key,
            "optimized_title": optimized_title,
            "optimized_description": optimized_description,
            "platform_enhancements": platform_enhancements,
            "technical_specs": {
                "title_length": len(optimized_title["title"]),
                "title_limit": platform_specs["title_max_chars"],
                "description_length": len(optimized_description["description"]),
                "description_limit": platform_specs["description_max_chars"]
            },
            "optimization_score": self._calculate_platform_optimization_score(
                optimized_title, optimized_description, platform_specs
            )
        }
    
    async def _optimize_title_for_platform(
        self,
        original_title: str,
        platform_specs: Dict[str, Any],
        podcast_type: PodcastType,
        goal: OptimizationGoal
    ) -> Dict[str, Any]:
        """Optimize episode title for platform"""
        
        max_chars = platform_specs["title_max_chars"]
        
        # Generate optimized title using AI
        title_prompt = f"""
        Optimize this podcast episode title for maximum {goal.value}:
        Original: {original_title}
        Podcast Type: {podcast_type.value}
        Platform: Focus on searchability and engagement
        Max Characters: {max_chars}
        
        Create a compelling title that:
        1. Includes relevant keywords
        2. Creates curiosity/urgency
        3. Clearly indicates value
        4. Fits character limit
        5. Matches {podcast_type.value} format expectations
        """
        
        try:
            ai_titles = await sarvam_service.generate_multilingual_titles(
                title_prompt, languages=["english"], count=3
            )
            
            optimized_titles = ai_titles.get("english", [original_title])[:3]
            
            # Select best title based on optimization criteria
            best_title = self._select_best_title(optimized_titles, max_chars, goal)
            
            return {
                "title": best_title,
                "alternatives": optimized_titles[:2],
                "optimization_factors": [
                    "Keyword placement optimized",
                    "Character count within limits", 
                    "Emotional triggers included",
                    "Search intent aligned"
                ],
                "seo_score": self._calculate_title_seo_score(best_title, podcast_type)
            }
            
        except Exception as e:
            return {
                "title": original_title[:max_chars],
                "alternatives": [original_title],
                "optimization_factors": ["Fallback: Original title truncated"],
                "seo_score": 50
            }
    
    async def _optimize_description_for_platform(
        self,
        original_description: str,
        platform_specs: Dict[str, Any],
        topics: List[str],
        goal: OptimizationGoal
    ) -> Dict[str, Any]:
        """Optimize episode description for platform"""
        
        max_chars = platform_specs["description_max_chars"]
        
        # Generate optimized description
        description_prompt = f"""
        Create an optimized podcast episode description:
        Original: {original_description[:500]}
        Topics: {', '.join(topics)}
        Goal: {goal.value}
        Max Characters: {max_chars}
        
        Include:
        1. Compelling hook in first sentence
        2. Key topics and takeaways
        3. Guest information (if applicable)
        4. Clear calls-to-action
        5. Relevant keywords naturally integrated
        6. Episode highlights/timestamps
        """
        
        try:
            ai_descriptions = await sarvam_service.generate_regional_description(
                f"Podcast: {' '.join(topics)}", language="english"
            )
            
            optimized_description = ai_descriptions[:max_chars] if ai_descriptions else original_description[:max_chars]
            
            # Add platform-specific elements
            enhanced_description = self._enhance_description_for_platform(
                optimized_description, platform_specs, topics
            )
            
            return {
                "description": enhanced_description,
                "optimization_elements": [
                    "SEO keywords integrated",
                    "Call-to-action included",
                    "Topic keywords highlighted",
                    "Platform-specific formatting"
                ],
                "keyword_density": self._calculate_keyword_density(enhanced_description, topics),
                "readability_score": self._calculate_readability_score(enhanced_description)
            }
            
        except Exception as e:
            return {
                "description": original_description[:max_chars],
                "optimization_elements": ["Fallback: Original description"],
                "keyword_density": 0,
                "readability_score": 60
            }
    
    def _enhance_description_for_platform(
        self,
        description: str,
        platform_specs: Dict[str, Any],
        topics: List[str]
    ) -> str:
        """Add platform-specific enhancements to description"""
        
        enhanced = description
        
        # Add topic hashtags if within character limit
        hashtags = [f"#{topic.replace(' ', '').lower()}" for topic in topics[:5]]
        hashtag_string = " ".join(hashtags)
        
        if len(enhanced + "\n\n" + hashtag_string) < platform_specs["description_max_chars"]:
            enhanced += f"\n\n{hashtag_string}"
        
        # Add subscribe CTA
        cta = "\n\n🎧 Subscribe for more episodes!\n💬 Share your thoughts in the comments!"
        if len(enhanced + cta) < platform_specs["description_max_chars"]:
            enhanced += cta
        
        return enhanced
    
    async def _generate_content_suggestions(
        self,
        episode: PodcastEpisode,
        podcast_type: PodcastType,
        goal: OptimizationGoal
    ) -> Dict[str, Any]:
        """Generate content improvement suggestions"""
        
        suggestions = {
            "structural_improvements": [],
            "engagement_tactics": [],
            "seo_enhancements": [],
            "monetization_opportunities": [],
            "content_expansion": []
        }
        
        # Structural improvements based on type
        if podcast_type == PodcastType.INTERVIEW:
            suggestions["structural_improvements"] = [
                "Start with compelling guest introduction",
                "Prepare unique questions not asked elsewhere",
                "Create quotable moments for social media",
                "End with clear next steps for listeners"
            ]
        elif podcast_type == PodcastType.SOLO_COMMENTARY:
            suggestions["structural_improvements"] = [
                "Open with personal hook or story",
                "Break content into clear segments",
                "Use transitions between topics",
                "Include direct listener questions"
            ]
        
        # Engagement tactics
        suggestions["engagement_tactics"] = [
            "Ask listeners direct questions",
            "Share personal anecdotes",
            "Reference current events or trends",
            "Create interactive segments",
            "Encourage social media sharing"
        ]
        
        # SEO enhancements
        suggestions["seo_enhancements"] = [
            f"Include '{episode.topics[0]}' keyword 3-5 times naturally",
            "Create searchable episode titles",
            "Add detailed show notes with keywords",
            "Optimize for voice search queries",
            "Link to relevant resources and websites"
        ]
        
        # Goal-specific suggestions
        if goal == OptimizationGoal.MONETIZATION:
            suggestions["monetization_opportunities"] = [
                "Integrate sponsor mentions naturally",
                "Promote premium content or courses",
                "Mention affiliate products relevant to topic",
                "Create exclusive bonus content",
                "Offer consultation services"
            ]
        elif goal == OptimizationGoal.GROWTH:
            suggestions["content_expansion"] = [
                "Create video version for YouTube",
                "Extract quote cards for social media",
                "Develop blog post from key points",
                "Create email newsletter content",
                "Plan follow-up episodes on topic"
            ]
        
        return suggestions
    
    async def _analyze_podcast_seo(
        self,
        episode: PodcastEpisode,
        platforms: List[PodcastPlatform]
    ) -> Dict[str, Any]:
        """Analyze and provide SEO recommendations"""
        
        seo_analysis = {
            "title_analysis": {},
            "description_analysis": {},
            "keyword_analysis": {},
            "competition_analysis": {},
            "improvement_recommendations": []
        }
        
        # Title SEO analysis
        title_score = self._calculate_title_seo_score(episode.title, PodcastType.EDUCATIONAL)
        seo_analysis["title_analysis"] = {
            "current_score": title_score,
            "length": len(episode.title),
            "keyword_presence": any(topic.lower() in episode.title.lower() for topic in episode.topics),
            "emotional_triggers": self._detect_emotional_triggers(episode.title),
            "improvements_needed": title_score < 70
        }
        
        # Description SEO analysis
        desc_score = self._calculate_readability_score(episode.description)
        seo_analysis["description_analysis"] = {
            "readability_score": desc_score,
            "length": len(episode.description),
            "keyword_density": self._calculate_keyword_density(episode.description, episode.topics),
            "call_to_action_present": self._has_call_to_action(episode.description),
            "improvements_needed": desc_score < 60
        }
        
        # Keyword analysis
        seo_analysis["keyword_analysis"] = {
            "primary_topics": episode.topics,
            "keyword_difficulty": await self._estimate_keyword_difficulty(episode.topics),
            "search_volume_estimate": "Medium-High",  # Would integrate with real tools
            "long_tail_opportunities": self._generate_long_tail_keywords(episode.topics)
        }
        
        # Improvement recommendations
        recommendations = []
        if title_score < 70:
            recommendations.append("Optimize title with relevant keywords and emotional triggers")
        if desc_score < 60:
            recommendations.append("Improve description readability and structure")
        if not self._has_call_to_action(episode.description):
            recommendations.append("Add clear call-to-action in description")
        
        seo_analysis["improvement_recommendations"] = recommendations
        
        return seo_analysis
    
    def _create_distribution_strategy(
        self,
        episode: PodcastEpisode,
        platforms: List[PodcastPlatform],
        podcast_type: PodcastType
    ) -> Dict[str, Any]:
        """Create comprehensive distribution strategy"""
        
        strategy = {
            "primary_platforms": [],
            "secondary_platforms": [],
            "content_adaptation": {},
            "posting_schedule": {},
            "cross_promotion": {},
            "analytics_tracking": {}
        }
        
        # Categorize platforms by priority
        platform_priorities = {
            PodcastPlatform.SPOTIFY: 10,
            PodcastPlatform.APPLE_PODCASTS: 9,
            PodcastPlatform.GOOGLE_PODCASTS: 8,
            PodcastPlatform.YOUTUBE: 9 if podcast_type in [PodcastType.EDUCATIONAL, PodcastType.INTERVIEW] else 7
        }
        
        sorted_platforms = sorted(platforms, key=lambda p: platform_priorities.get(p, 5), reverse=True)
        strategy["primary_platforms"] = [p.value for p in sorted_platforms[:2]]
        strategy["secondary_platforms"] = [p.value for p in sorted_platforms[2:]]
        
        # Content adaptation strategy
        strategy["content_adaptation"] = {
            "full_episode": "Distribute complete episode across all platforms",
            "highlight_clips": "Create 2-3 minute clips for social media",
            "quote_cards": "Extract 5-7 quotable moments as graphics",
            "blog_post": "Convert key points into SEO-optimized blog content",
            "social_snippets": "Create platform-specific social media content"
        }
        
        # Posting schedule
        strategy["posting_schedule"] = {
            "primary_release": "Simultaneous release on primary platforms",
            "social_promotion": "24-48 hours of social media promotion",
            "follow_up_content": "Weekly follow-up with related content",
            "repurposing": "Monthly highlight reel of best moments"
        }
        
        # Cross-promotion tactics
        strategy["cross_promotion"] = [
            "Email newsletter announcement",
            "Social media teasers 24h before release",
            "Guest cross-promotion if applicable",
            "Community engagement across platforms",
            "Collaboration with other podcasters"
        ]
        
        return strategy
    
    def _predict_episode_performance(
        self,
        episode: PodcastEpisode,
        podcast_type: PodcastType,
        goal: OptimizationGoal,
        platforms: List[PodcastPlatform]
    ) -> Dict[str, Any]:
        """Predict episode performance across platforms"""
        
        # Base performance metrics (would use ML models in production)
        base_metrics = {
            PodcastType.INTERVIEW: {"downloads": (500, 5000), "completion_rate": (65, 85)},
            PodcastType.EDUCATIONAL: {"downloads": (300, 3000), "completion_rate": (70, 90)},
            PodcastType.SOLO_COMMENTARY: {"downloads": (200, 2000), "completion_rate": (60, 80)},
            PodcastType.STORYTELLING: {"downloads": (400, 4000), "completion_rate": (75, 95)}
        }
        
        base_perf = base_metrics.get(podcast_type, {"downloads": (200, 2000), "completion_rate": (60, 80)})
        
        # Calculate optimization multiplier
        title_score = self._calculate_title_seo_score(episode.title, podcast_type)
        desc_score = self._calculate_readability_score(episode.description)
        overall_score = (title_score + desc_score) / 2
        
        multiplier = 1 + (overall_score / 100)
        
        predicted_downloads_min = int(base_perf["downloads"][0] * multiplier)
        predicted_downloads_max = int(base_perf["downloads"][1] * multiplier)
        
        return {
            "optimization_score": round(overall_score, 1),
            "predicted_downloads_range": f"{predicted_downloads_min:,} - {predicted_downloads_max:,}",
            "predicted_completion_rate": f"{base_perf['completion_rate'][0]}% - {base_perf['completion_rate'][1]}%",
            "growth_potential": "High" if overall_score > 75 else "Medium" if overall_score > 50 else "Needs Improvement",
            "platform_performance": {
                platform.value: {
                    "expected_reach": f"{predicted_downloads_min//len(platforms):,} - {predicted_downloads_max//len(platforms):,}",
                    "engagement_prediction": "Above average" if overall_score > 70 else "Average"
                } for platform in platforms
            },
            "success_factors": [
                "Strong title optimization" if title_score > 70 else "Title needs improvement",
                "Good description quality" if desc_score > 70 else "Description needs enhancement",
                f"Optimal length for {podcast_type.value}" if 15 <= episode.duration_minutes <= 60 else "Consider adjusting episode length",
                "Topics aligned with audience interests"
            ]
        }
    
    def _calculate_title_seo_score(self, title: str, podcast_type: PodcastType) -> int:
        """Calculate SEO score for podcast title"""
        
        score = 0
        
        # Length optimization (20 points)
        if 30 <= len(title) <= 60:
            score += 20
        elif 20 <= len(title) <= 80:
            score += 15
        else:
            score += 5
        
        # Keyword presence (25 points)
        if any(keyword in title.lower() for keyword in ["how to", "guide", "tips", "secrets", "ultimate"]):
            score += 25
        elif any(keyword in title.lower() for keyword in ["best", "top", "complete", "step by step"]):
            score += 20
        else:
            score += 10
        
        # Emotional triggers (20 points)
        emotional_words = ["secret", "ultimate", "insider", "exclusive", "proven", "shocking", "amazing"]
        if any(word in title.lower() for word in emotional_words):
            score += 20
        
        # Numbers and specificity (15 points)
        if re.search(r'\d+', title):
            score += 15
        
        # Type-specific optimization (20 points)
        if podcast_type == PodcastType.INTERVIEW and any(word in title.lower() for word in ["with", "interview", "talks"]):
            score += 20
        elif podcast_type == PodcastType.EDUCATIONAL and any(word in title.lower() for word in ["learn", "master", "understand"]):
            score += 20
        else:
            score += 10
        
        return min(score, 100)
    
    def _calculate_readability_score(self, text: str) -> int:
        """Calculate readability score for description"""
        
        if not text:
            return 0
        
        words = text.split()
        sentences = text.split('.')
        
        if len(sentences) == 0:
            return 50
        
        avg_sentence_length = len(words) / len(sentences)
        
        # Flesch Reading Ease approximation
        if avg_sentence_length <= 15:
            score = 90
        elif avg_sentence_length <= 20:
            score = 75
        elif avg_sentence_length <= 25:
            score = 60
        else:
            score = 45
        
        # Bonus for clear structure
        if '\n' in text or '•' in text or any(marker in text for marker in ['1.', '2.', '3.']):
            score += 10
        
        return min(score, 100)
    
    def _calculate_keyword_density(self, text: str, keywords: List[str]) -> float:
        """Calculate keyword density percentage"""
        
        if not text or not keywords:
            return 0
        
        words = text.lower().split()
        total_words = len(words)
        
        keyword_count = 0
        for keyword in keywords:
            keyword_count += text.lower().count(keyword.lower())
        
        return round((keyword_count / total_words) * 100, 2) if total_words > 0 else 0
    
    def _has_call_to_action(self, text: str) -> bool:
        """Check if text contains call-to-action"""
        cta_phrases = ["subscribe", "follow", "share", "comment", "like", "visit", "check out", "listen"]
        return any(phrase in text.lower() for phrase in cta_phrases)
    
    def _detect_emotional_triggers(self, text: str) -> List[str]:
        """Detect emotional trigger words in text"""
        triggers = ["secret", "ultimate", "insider", "exclusive", "proven", "shocking", "amazing", "incredible"]
        return [trigger for trigger in triggers if trigger in text.lower()]
    
    def _select_best_title(self, titles: List[str], max_chars: int, goal: OptimizationGoal) -> str:
        """Select the best title from options"""
        
        scored_titles = []
        
        for title in titles:
            if len(title) <= max_chars:
                score = self._calculate_title_seo_score(title, PodcastType.EDUCATIONAL)
                scored_titles.append((title, score))
        
        if scored_titles:
            return max(scored_titles, key=lambda x: x[1])[0]
        else:
            # Return truncated first title if none fit
            return titles[0][:max_chars] if titles else "Podcast Episode"
    
    async def _estimate_keyword_difficulty(self, keywords: List[str]) -> Dict[str, str]:
        """Estimate keyword difficulty (mock implementation)"""
        
        difficulty_map = {}
        for keyword in keywords:
            # Mock difficulty based on keyword characteristics
            if len(keyword.split()) >= 3:
                difficulty_map[keyword] = "Low"
            elif any(word in keyword.lower() for word in ["how", "what", "why", "best"]):
                difficulty_map[keyword] = "Medium"
            else:
                difficulty_map[keyword] = "High"
        
        return difficulty_map
    
    def _generate_long_tail_keywords(self, topics: List[str]) -> List[str]:
        """Generate long-tail keyword opportunities"""
        
        long_tail = []
        for topic in topics[:3]:  # Focus on top 3 topics
            long_tail.extend([
                f"how to {topic.lower()}",
                f"best {topic.lower()} tips",
                f"{topic.lower()} for beginners", 
                f"complete guide to {topic.lower()}",
                f"{topic.lower()} explained"
            ])
        
        return long_tail[:10]  # Return top 10
    
    def _get_platform_enhancements(
        self,
        episode: PodcastEpisode,
        platform: str,
        podcast_type: PodcastType
    ) -> List[str]:
        """Get platform-specific enhancement suggestions"""
        
        enhancements = {
            "spotify": [
                "Create custom playlist featuring this episode",
                "Use Spotify's poll feature for listener engagement",
                "Submit for Spotify editorial consideration",
                "Leverage Spotify's social sharing features"
            ],
            "apple_podcasts": [
                "Optimize for Apple Podcasts categories",
                "Encourage listener reviews and ratings",
                "Submit for Apple's editorial features",
                "Use Apple's analytics for optimization"
            ],
            "youtube": [
                "Create compelling thumbnail design",
                "Add video elements (slides, graphics)",
                "Use YouTube's community features",
                "Optimize for YouTube search algorithm"
            ],
            "google_podcasts": [
                "Optimize for Google Search integration",
                "Use structured data markup",
                "Focus on voice search optimization",
                "Integrate with Google Assistant features"
            ]
        }
        
        return enhancements.get(platform, [])
    
    def _calculate_platform_optimization_score(
        self,
        title_opt: Dict[str, Any],
        desc_opt: Dict[str, Any],
        platform_specs: Dict[str, Any]
    ) -> int:
        """Calculate overall optimization score for platform"""
        
        title_score = title_opt.get("seo_score", 50)
        desc_score = desc_opt.get("readability_score", 50)
        
        # Platform-specific bonuses
        platform_bonus = 0
        if title_opt["title"] and len(title_opt["title"]) <= platform_specs["title_max_chars"]:
            platform_bonus += 10
        
        if desc_opt["description"] and len(desc_opt["description"]) <= platform_specs["description_max_chars"]:
            platform_bonus += 10
        
        overall_score = ((title_score + desc_score) / 2) + platform_bonus
        return min(int(overall_score), 100)

# Create service instance
podcast_optimizer = PodcastOptimizer()