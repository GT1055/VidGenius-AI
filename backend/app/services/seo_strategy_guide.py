"""
VidGenius AI - SEO Strategy Guide for Different Content Types
Comprehensive SEO optimization strategies based on content category and audience
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

class ContentType(Enum):
    """Content type categories"""
    MUSIC = "music"
    GAMING = "gaming"
    EDUCATIONAL = "educational"
    ENTERTAINMENT = "entertainment"
    VLOG = "vlog"
    TECH_REVIEW = "tech_review"
    COOKING = "cooking"
    FITNESS = "fitness"
    BUSINESS = "business"
    NEWS = "news"
    KIDS = "kids"
    TUTORIAL = "tutorial"

@dataclass
class SEOStrategy:
    """SEO strategy for specific content type"""
    content_type: ContentType
    title_strategy: Dict[str, Any]
    description_strategy: Dict[str, Any]
    tags_strategy: Dict[str, Any]
    thumbnail_strategy: Dict[str, Any]
    timing_strategy: Dict[str, Any]
    engagement_strategy: Dict[str, Any]
    performance_metrics: Dict[str, Any]

class SEOStrategyGuide:
    """Comprehensive SEO strategy guide for YouTube content optimization"""
    
    def __init__(self):
        self.strategies = self._initialize_strategies()
    
    def get_strategy(self, content_type: str) -> SEOStrategy:
        """Get SEO strategy for specific content type"""
        content_enum = ContentType(content_type.lower())
        return self.strategies.get(content_enum, self._get_default_strategy())
    
    def get_all_strategies(self) -> Dict[str, SEOStrategy]:
        """Get all available SEO strategies"""
        return {ct.value: strategy for ct, strategy in self.strategies.items()}
    
    def get_cross_content_tips(self) -> Dict[str, List[str]]:
        """Get universal SEO tips that apply to all content types"""
        return {
            "title_optimization": [
                "Keep titles between 50-60 characters for optimal display",
                "Include primary keyword in first 3 words",
                "Use power words (Ultimate, Complete, Best, Secrets)",
                "Add numbers for specificity (5 Tips, 10 Ways, 2024 Guide)",
                "Create urgency or curiosity gaps",
                "Avoid clickbait - deliver on your promise"
            ],
            "description_optimization": [
                "Write compelling first 125 characters (shows in search)",
                "Include 3-5 relevant keywords naturally",
                "Add timestamps for longer videos",
                "Include social media links and website",
                "Use relevant hashtags (3-5 max)",
                "Add call-to-action for engagement"
            ],
            "tags_optimization": [
                "Use 10-15 relevant tags maximum",
                "Include mix of broad and specific tags",
                "Add competitor channel names (if relevant)",
                "Use long-tail keyword variations",
                "Include misspellings of common terms",
                "Add location tags for local content"
            ],
            "thumbnail_optimization": [
                "Use high contrast colors and large text",
                "Include faces with strong emotions",
                "Maintain brand consistency",
                "Test different variants",
                "Optimize for mobile viewing",
                "Use A/B testing for best performance"
            ],
            "timing_and_consistency": [
                "Post when your audience is most active",
                "Maintain consistent upload schedule",
                "Consider time zones of target audience",
                "Use YouTube Analytics to find optimal times",
                "Plan content calendar 2-4 weeks ahead",
                "Batch create content for consistency"
            ]
        }
    
    def analyze_content_and_suggest_strategy(
        self,
        title: str,
        description: str,
        tags: List[str],
        content_type: str = "auto"
    ) -> Dict[str, Any]:
        """Analyze content and suggest optimization strategy"""
        
        # Auto-detect content type if not specified
        if content_type == "auto":
            content_type = self._detect_content_type(title, description, tags)
        
        strategy = self.get_strategy(content_type)
        
        # Analyze current content
        title_analysis = self._analyze_title(title, strategy.title_strategy)
        description_analysis = self._analyze_description(description, strategy.description_strategy)
        tags_analysis = self._analyze_tags(tags, strategy.tags_strategy)
        
        # Generate specific recommendations
        recommendations = self._generate_recommendations(
            title_analysis, description_analysis, tags_analysis, strategy
        )
        
        return {
            "detected_content_type": content_type,
            "current_analysis": {
                "title": title_analysis,
                "description": description_analysis,
                "tags": tags_analysis,
                "overall_seo_score": self._calculate_overall_score(title_analysis, description_analysis, tags_analysis)
            },
            "optimization_strategy": strategy,
            "recommendations": recommendations,
            "expected_improvements": self._estimate_improvements(recommendations)
        }
    
    def _initialize_strategies(self) -> Dict[ContentType, SEOStrategy]:
        """Initialize all SEO strategies"""
        
        strategies = {}
        
        # MUSIC Content Strategy
        strategies[ContentType.MUSIC] = SEOStrategy(
            content_type=ContentType.MUSIC,
            title_strategy={
                "optimal_length": "45-55 characters",
                "key_elements": ["song title", "artist name", "genre", "year"],
                "power_words": ["Official", "Music Video", "Lyrics", "Audio", "Hit", "New", "Latest"],
                "patterns": [
                    "[Artist Name] - [Song Title] (Official Music Video)",
                    "[Song Title] | [Artist] | [Genre] Music 2024",
                    "New [Genre] Hit: [Song Title] by [Artist]"
                ],
                "avoid": ["Generic titles", "Too many emojis", "All caps"]
            },
            description_strategy={
                "template": "🎵 Song: {song_title}\n👤 Artist: {artist}\n🎼 Genre: {genre}\n📅 Release: {year}\n\n{song_description}\n\n🔔 Subscribe for more music!\n📱 Follow us: {social_links}\n\n#music #{genre} #{artist}",
                "key_sections": ["Song details", "Artist info", "Release info", "Social links", "Hashtags"],
                "keywords_density": "2-3% for main keywords",
                "call_to_action": "Subscribe, like, and share for more music!"
            },
            tags_strategy={
                "primary_tags": ["song title", "artist name", "genre"],
                "secondary_tags": ["music", "audio", "official", "new music", "latest"],
                "long_tail": ["artist name + genre", "song title + lyrics", "genre + year"],
                "trending_tags": ["music 2024", "viral music", "trending songs"],
                "total_recommended": "12-15 tags"
            },
            thumbnail_strategy={
                "style": "vibrant, artistic",
                "elements": ["Artist photo", "Song title", "Colorful background"],
                "colors": ["Bright, contrasting colors", "Match album art"],
                "text": "Large, readable font with song title",
                "emotions": "Match song mood (happy, sad, energetic)"
            },
            timing_strategy={
                "best_days": ["Friday", "Saturday", "Sunday"],
                "best_times": ["2-4 PM", "7-9 PM"],
                "avoid": ["Monday morning", "Late night"],
                "frequency": "2-3 times per week",
                "special_timing": "Release on Fridays for weekend listening"
            },
            engagement_strategy={
                "encourage": ["Comments about favorite part", "Share with friends", "Add to playlists"],
                "community": "Respond to comments within 2-4 hours",
                "collaborations": "Feature other artists, remix contests",
                "live_engagement": "Live premieres for new releases"
            },
            performance_metrics={
                "target_ctr": "7-9%",
                "avg_view_duration": "60-70%",
                "engagement_rate": "4-6%",
                "growth_indicators": ["Playlist adds", "Shares", "Comments quality"]
            }
        )
        
        # GAMING Content Strategy
        strategies[ContentType.GAMING] = SEOStrategy(
            content_type=ContentType.GAMING,
            title_strategy={
                "optimal_length": "50-60 characters", 
                "key_elements": ["game name", "gameplay type", "achievement/challenge"],
                "power_words": ["Epic", "Insane", "Ultimate", "Pro", "Crazy", "World Record", "First Time"],
                "patterns": [
                    "[Game] - [Epic Moment/Challenge] + [Reaction]",
                    "I Finally Beat [Boss/Level] in [Game]!",
                    "[Game] but [Unique Challenge/Twist]"
                ],
                "trending_additions": ["Game updates", "New character", "Season info"]
            },
            description_strategy={
                "template": "🎮 Game: {game_title}\n🎯 Challenge: {challenge}\n⏱️ Timestamps:\n0:00 Intro\n{timestamps}\n\n{gameplay_description}\n\n🔔 Subscribe for daily gaming!\n💬 Discord: {discord_link}\n🐦 Twitter: {twitter}\n\n#{game} #gaming #{genre}",
                "key_sections": ["Game info", "Timestamps", "Challenge description", "Social links"],
                "keywords_density": "3-4% for game-related keywords",
                "call_to_action": "Like if you enjoyed, subscribe for more gaming content!"
            },
            tags_strategy={
                "primary_tags": ["game name", "gameplay type", "platform"],
                "secondary_tags": ["gaming", "walkthrough", "gameplay", "review", "tips"],
                "long_tail": ["game name + challenge", "character name + strategy"],
                "trending_tags": ["gaming 2024", "new update", "season pass"],
                "total_recommended": "15-20 tags"
            },
            thumbnail_strategy={
                "style": "high-energy, action-packed",
                "elements": ["Game character", "Action scene", "Reaction face", "Game logo"],
                "colors": ["Bright neon", "High contrast", "Game brand colors"],
                "text": "Large bold text with challenge/achievement",
                "emotions": "Excitement, surprise, victory"
            },
            timing_strategy={
                "best_days": ["Thursday", "Friday", "Saturday"],
                "best_times": ["3-5 PM", "8-10 PM"],
                "avoid": ["Monday", "Tuesday morning"],
                "frequency": "Daily or every other day",
                "special_timing": "Game release days, update launches"
            },
            engagement_strategy={
                "encourage": ["Share game strategies", "Challenge attempts", "Favorite moments"],
                "community": "Gaming discussions, tips sharing",
                "collaborations": "Multiplayer sessions, tournaments",
                "live_engagement": "Live streams, community challenges"
            },
            performance_metrics={
                "target_ctr": "8-12%",
                "avg_view_duration": "55-65%", 
                "engagement_rate": "5-8%",
                "growth_indicators": ["Subscriber growth", "Community posts engagement"]
            }
        )
        
        # EDUCATIONAL Content Strategy
        strategies[ContentType.EDUCATIONAL] = SEOStrategy(
            content_type=ContentType.EDUCATIONAL,
            title_strategy={
                "optimal_length": "55-65 characters",
                "key_elements": ["topic", "learning outcome", "difficulty level"],
                "power_words": ["Learn", "Master", "Complete Guide", "Explained", "Tutorial", "Beginner"],
                "patterns": [
                    "How to [Skill/Topic] - Complete Beginner Guide",
                    "[Topic] Explained in [Time] Minutes",
                    "Master [Skill] with These [Number] Tips"
                ],
                "avoid": ["Overly technical jargon", "Vague promises"]
            },
            description_strategy={
                "template": "📚 In this tutorial: {learning_objectives}\n\n⏱️ Timestamps:\n{detailed_timestamps}\n\n🎯 What you'll learn:\n{skills_gained}\n\n📖 Resources:\n{additional_resources}\n\n🔔 Subscribe for more tutorials!\n\n#{topic} #tutorial #education #learn{topic}",
                "key_sections": ["Learning objectives", "Detailed timestamps", "Resources", "Prerequisites"],
                "keywords_density": "2-3% educational keywords",
                "call_to_action": "Subscribe and hit the bell for educational content!"
            },
            tags_strategy={
                "primary_tags": ["main topic", "tutorial", "education"],
                "secondary_tags": ["how to", "learn", "guide", "tips", "beginner"],
                "long_tail": ["how to + topic", "topic + for beginners", "topic + tutorial"],
                "trending_tags": ["online learning", "skill development", "educational"],
                "total_recommended": "10-12 tags"
            },
            thumbnail_strategy={
                "style": "clean, professional",
                "elements": ["Clear title", "Topic visualization", "Professional presenter"],
                "colors": ["Trust-building colors", "Clean contrasts"],
                "text": "Clear, readable title with key benefit",
                "emotions": "Confidence, trustworthiness"
            },
            timing_strategy={
                "best_days": ["Tuesday", "Wednesday", "Thursday"],
                "best_times": ["9-11 AM", "1-3 PM", "7-9 PM"],
                "avoid": ["Weekend mornings", "Friday nights"],
                "frequency": "2-3 times per week",
                "special_timing": "Before exam seasons, start of school terms"
            },
            engagement_strategy={
                "encourage": ["Questions in comments", "Practice attempts", "Success stories"],
                "community": "Study groups, Q&A sessions",
                "collaborations": "Expert interviews, co-teaching",
                "live_engagement": "Live Q&A, office hours"
            },
            performance_metrics={
                "target_ctr": "5-7%",
                "avg_view_duration": "70-80%",
                "engagement_rate": "3-5%",
                "growth_indicators": ["Watch time", "Saves", "Shares to study groups"]
            }
        )
        
        # Add more content types...
        strategies[ContentType.VLOG] = self._create_vlog_strategy()
        strategies[ContentType.TECH_REVIEW] = self._create_tech_review_strategy()
        strategies[ContentType.COOKING] = self._create_cooking_strategy()
        
        return strategies
    
    def _create_vlog_strategy(self) -> SEOStrategy:
        """Create vlog content strategy"""
        return SEOStrategy(
            content_type=ContentType.VLOG,
            title_strategy={
                "optimal_length": "45-55 characters",
                "key_elements": ["activity/event", "personal touch", "location/timing"],
                "power_words": ["Day in Life", "Behind Scenes", "Real Talk", "Journey", "Adventure"],
                "patterns": [
                    "A Day in My Life as a [Role/Job]",
                    "My [Event/Experience] Journey",
                    "[Location] Adventures | Travel Vlog"
                ],
                "personal_touch": "Include personal experiences, emotions"
            },
            description_strategy={
                "template": "✨ Today's adventure: {main_activity}\n📍 Location: {location}\n\n⏱️ What happens:\n{activity_breakdown}\n\n💭 My thoughts: {personal_reflection}\n\n📱 Follow my journey:\n{social_media_links}\n\n#vlog #dayinmylife #{activity} #{location}",
                "key_sections": ["Personal story", "Location/activity", "Timestamps", "Reflection"],
                "keywords_density": "1-2% lifestyle keywords",
                "call_to_action": "Join my journey - subscribe for weekly vlogs!"
            },
            tags_strategy={
                "primary_tags": ["vlog", "day in life", "lifestyle"],
                "secondary_tags": ["daily routine", "personal", "real life", "journey"],
                "long_tail": ["day in life + profession", "lifestyle + location"],
                "trending_tags": ["lifestyle content", "daily vlog", "personal story"],
                "total_recommended": "8-12 tags"
            },
            thumbnail_strategy={
                "style": "personal, authentic",
                "elements": ["Your face", "Activity preview", "Location/setting"],
                "colors": ["Warm, inviting tones", "Natural lighting"],
                "text": "Minimal text, focus on emotion",
                "emotions": "Genuine emotions, relatable expressions"
            },
            timing_strategy={
                "best_days": ["Sunday", "Wednesday", "Friday"],
                "best_times": ["5-7 PM", "8-10 PM"],
                "avoid": ["Monday morning", "Very late night"],
                "frequency": "2-4 times per week",
                "special_timing": "Evening uploads for relaxation viewing"
            },
            engagement_strategy={
                "encourage": ["Share similar experiences", "Ask questions", "Personal connections"],
                "community": "Personal interactions, life advice sharing",
                "collaborations": "Friend features, family involvement",
                "live_engagement": "Live chats, Q&A about life"
            },
            performance_metrics={
                "target_ctr": "6-8%",
                "avg_view_duration": "50-60%",
                "engagement_rate": "4-6%",
                "growth_indicators": ["Community building", "Loyal subscriber base"]
            }
        )
    
    def _create_tech_review_strategy(self) -> SEOStrategy:
        """Create tech review content strategy"""
        return SEOStrategy(
            content_type=ContentType.TECH_REVIEW,
            title_strategy={
                "optimal_length": "50-60 characters",
                "key_elements": ["product name", "verdict/opinion", "comparison"],
                "power_words": ["Review", "Honest", "Worth It?", "vs", "Best", "Worst", "Truth"],
                "patterns": [
                    "[Product] Review - Worth the Hype?",
                    "[Product A] vs [Product B] - Which Wins?",
                    "The Truth About [Product] After [Time Period]"
                ],
                "trending_additions": ["Latest model", "Price drops", "vs competition"]
            },
            description_strategy={
                "template": "📱 Product: {product_name}\n💰 Price: {price_info}\n⭐ My Rating: {rating}/10\n\n⏱️ Review Breakdown:\n{detailed_timestamps}\n\n✅ Pros:\n{pros_list}\n\n❌ Cons:\n{cons_list}\n\n🔗 Purchase links: {affiliate_links}\n\n#tech #{product} #review #technology",
                "key_sections": ["Product specs", "Rating", "Pros/Cons", "Purchase info"],
                "keywords_density": "3-4% product-related keywords",
                "call_to_action": "What's your experience? Comment below!"
            },
            tags_strategy={
                "primary_tags": ["product name", "review", "tech"],
                "secondary_tags": ["technology", "gadget", "unboxing", "honest review"],
                "long_tail": ["product + review", "product + vs competitor", "is product worth it"],
                "trending_tags": ["tech 2024", "latest tech", "gadget review"],
                "total_recommended": "12-15 tags"
            },
            thumbnail_strategy={
                "style": "clean, product-focused",
                "elements": ["Product image", "Rating/score", "vs comparison"],
                "colors": ["Tech-appropriate colors", "Product branding"],
                "text": "Clear verdict or comparison",
                "emotions": "Trustworthy, analytical"
            },
            timing_strategy={
                "best_days": ["Tuesday", "Wednesday", "Thursday"],
                "best_times": ["10 AM-12 PM", "2-4 PM"],
                "avoid": ["Weekend evenings", "Monday morning"],
                "frequency": "1-2 times per week",
                "special_timing": "Product launch days, sale periods"
            },
            engagement_strategy={
                "encourage": ["Share experiences", "Ask technical questions", "Request comparisons"],
                "community": "Tech discussions, troubleshooting help",
                "collaborations": "Other tech reviewers, brand partnerships",
                "live_engagement": "Live unboxings, Q&A sessions"
            },
            performance_metrics={
                "target_ctr": "7-10%",
                "avg_view_duration": "60-70%",
                "engagement_rate": "4-6%",
                "growth_indicators": ["Subscriber loyalty", "Purchase influence"]
            }
        )
    
    def _create_cooking_strategy(self) -> SEOStrategy:
        """Create cooking content strategy"""
        return SEOStrategy(
            content_type=ContentType.COOKING,
            title_strategy={
                "optimal_length": "45-55 characters",
                "key_elements": ["dish name", "cooking method", "difficulty/time"],
                "power_words": ["Easy", "Quick", "Delicious", "Perfect", "Secret", "Authentic"],
                "patterns": [
                    "Easy [Dish] Recipe in [Time] Minutes",
                    "Perfect [Dish] - Restaurant Quality at Home",
                    "Secret to [Cooking Technique] [Dish]"
                ],
                "trending_additions": ["Healthy", "One-pot", "No-bake", "Vegan"]
            },
            description_strategy={
                "template": "🍳 Recipe: {dish_name}\n⏱️ Prep: {prep_time} | Cook: {cook_time}\n👥 Serves: {servings}\n\n📋 Ingredients:\n{ingredients_list}\n\n📝 Instructions:\n{step_by_step}\n\n💡 Tips: {cooking_tips}\n\n#cooking #{dish} #recipe #food",
                "key_sections": ["Recipe details", "Ingredients", "Instructions", "Tips"],
                "keywords_density": "2-3% food-related keywords",
                "call_to_action": "Try this recipe and share your results!"
            },
            tags_strategy={
                "primary_tags": ["recipe", "cooking", "dish name"],
                "secondary_tags": ["food", "easy recipe", "homemade", "delicious"],
                "long_tail": ["how to make + dish", "easy + dish + recipe"],
                "trending_tags": ["cooking 2024", "viral recipe", "comfort food"],
                "total_recommended": "10-15 tags"
            },
            thumbnail_strategy={
                "style": "appetizing, colorful",
                "elements": ["Final dish", "Key ingredients", "Cooking process"],
                "colors": ["Food-appropriate colors", "Warm, inviting tones"],
                "text": "Recipe name with appeal words",
                "emotions": "Appetite appeal, satisfaction"
            },
            timing_strategy={
                "best_days": ["Sunday", "Wednesday", "Thursday"],
                "best_times": ["11 AM-1 PM", "5-7 PM"],
                "avoid": ["Very early morning", "Late night"],
                "frequency": "2-3 times per week",
                "special_timing": "Meal planning days, before weekends"
            },
            engagement_strategy={
                "encourage": ["Share cooking attempts", "Recipe modifications", "Family reactions"],
                "community": "Recipe sharing, cooking tips exchange",
                "collaborations": "Other food creators, chef guests",
                "live_engagement": "Live cooking sessions, Q&A"
            },
            performance_metrics={
                "target_ctr": "8-11%",
                "avg_view_duration": "65-75%",
                "engagement_rate": "5-7%",
                "growth_indicators": ["Recipe saves", "Shares", "Comments with photos"]
            }
        )
    
    def _get_default_strategy(self) -> SEOStrategy:
        """Get default SEO strategy for unknown content types"""
        return SEOStrategy(
            content_type=ContentType.ENTERTAINMENT,
            title_strategy={
                "optimal_length": "50-60 characters",
                "key_elements": ["main topic", "hook/benefit", "urgency"],
                "power_words": ["Amazing", "Incredible", "Must-See", "Shocking", "Unbelievable"],
                "patterns": [
                    "[Intriguing Statement] + [Topic]",
                    "You Won't Believe What Happened When [Situation]",
                    "[Number] [Topic] That Will [Outcome]"
                ]
            },
            description_strategy={
                "template": "🎬 In this video: {video_summary}\n\n⏱️ Timestamps:\n{timestamps}\n\n💭 What do you think? Let me know in comments!\n\n🔔 Subscribe for more content!\n📱 Follow me: {social_links}\n\n#{topic} #content #viral",
                "key_sections": ["Video summary", "Timestamps", "Social links"],
                "keywords_density": "2-3%",
                "call_to_action": "Like, subscribe, and comment your thoughts!"
            },
            tags_strategy={
                "primary_tags": ["main topic", "content type", "entertainment"],
                "secondary_tags": ["viral", "trending", "popular", "must watch"],
                "long_tail": ["topic + entertainment", "topic + viral"],
                "trending_tags": ["trending 2024", "viral content"],
                "total_recommended": "10-12 tags"
            },
            thumbnail_strategy={
                "style": "eye-catching, high contrast",
                "elements": ["Strong visual", "Emotional expression", "Title text"],
                "colors": ["Bright, contrasting colors"],
                "text": "Large, bold text with main hook",
                "emotions": "Surprise, excitement, curiosity"
            },
            timing_strategy={
                "best_days": ["Thursday", "Friday", "Saturday"],
                "best_times": ["2-4 PM", "7-9 PM"],
                "avoid": ["Monday morning", "Very late night"],
                "frequency": "3-4 times per week",
                "special_timing": "Peak engagement hours"
            },
            engagement_strategy={
                "encourage": ["Share opinions", "Personal experiences", "Debates"],
                "community": "Active discussions, polls",
                "collaborations": "Guest appearances, challenges",
                "live_engagement": "Live reactions, community posts"
            },
            performance_metrics={
                "target_ctr": "7-10%",
                "avg_view_duration": "55-65%",
                "engagement_rate": "4-6%",
                "growth_indicators": ["Viral potential", "Share rates"]
            }
        )
    
    def _detect_content_type(self, title: str, description: str, tags: List[str]) -> str:
        """Auto-detect content type from title, description, and tags"""
        
        content_indicators = {
            "music": ["song", "music", "audio", "artist", "album", "lyrics", "official", "cover"],
            "gaming": ["game", "gaming", "gameplay", "play", "boss", "level", "character", "stream"],
            "educational": ["learn", "tutorial", "how to", "guide", "explain", "teach", "lesson", "course"],
            "cooking": ["recipe", "cook", "food", "kitchen", "ingredient", "meal", "dish", "chef"],
            "tech_review": ["review", "tech", "phone", "laptop", "gadget", "unboxing", "test", "vs"],
            "vlog": ["vlog", "day in life", "daily", "routine", "personal", "lifestyle", "journey"],
            "fitness": ["workout", "fitness", "exercise", "gym", "training", "health", "muscle"],
            "entertainment": ["funny", "comedy", "entertainment", "reaction", "challenge", "prank"]
        }
        
        text_to_analyze = f"{title} {description} {' '.join(tags)}".lower()
        
        content_scores = {}
        for content_type, indicators in content_indicators.items():
            score = sum(1 for indicator in indicators if indicator in text_to_analyze)
            content_scores[content_type] = score
        
        # Return content type with highest score, default to entertainment
        if max(content_scores.values()) > 0:
            return max(content_scores, key=content_scores.get)
        return "entertainment"
    
    def _analyze_title(self, title: str, title_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze title against strategy guidelines"""
        
        analysis = {
            "current_title": title,
            "length": len(title),
            "optimal_length_range": title_strategy.get("optimal_length", "50-60 characters"),
            "length_score": self._score_length(len(title), title_strategy.get("optimal_length", "50-60")),
            "has_power_words": self._check_power_words(title, title_strategy.get("power_words", [])),
            "keyword_placement": self._analyze_keyword_placement(title),
            "readability": self._analyze_readability(title),
            "emotional_appeal": self._analyze_emotional_appeal(title),
            "improvements": []
        }
        
        # Generate improvement suggestions
        if analysis["length_score"] < 0.8:
            if len(title) < 45:
                analysis["improvements"].append("Expand title for better SEO (aim for 50-60 characters)")
            else:
                analysis["improvements"].append("Shorten title for optimal display (aim for 50-60 characters)")
        
        if not analysis["has_power_words"]:
            power_words = title_strategy.get("power_words", [])[:3]
            analysis["improvements"].append(f"Add power words like: {', '.join(power_words)}")
        
        if analysis["emotional_appeal"] < 0.6:
            analysis["improvements"].append("Add emotional hooks or curiosity gaps")
        
        return analysis
    
    def _analyze_description(self, description: str, desc_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze description against strategy guidelines"""
        
        analysis = {
            "current_description": description,
            "length": len(description),
            "first_125_chars": description[:125] if description else "",
            "has_timestamps": ":" in description and any(char.isdigit() for char in description),
            "has_call_to_action": self._check_call_to_action(description),
            "has_social_links": self._check_social_links(description),
            "keyword_density": self._calculate_keyword_density(description),
            "hashtag_count": description.count("#") if description else 0,
            "improvements": []
        }
        
        # Generate improvement suggestions
        if len(description) < 125:
            analysis["improvements"].append("Expand description (minimum 125 characters for SEO)")
        
        if not analysis["has_call_to_action"]:
            analysis["improvements"].append("Add clear call-to-action (subscribe, like, comment)")
        
        if not analysis["has_timestamps"] and len(description) > 200:
            analysis["improvements"].append("Add timestamps for longer content")
        
        if analysis["hashtag_count"] < 3:
            analysis["improvements"].append("Add 3-5 relevant hashtags")
        
        return analysis
    
    def _analyze_tags(self, tags: List[str], tags_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze tags against strategy guidelines"""
        
        analysis = {
            "current_tags": tags,
            "tag_count": len(tags),
            "recommended_count": tags_strategy.get("total_recommended", "10-15"),
            "has_primary_tags": self._check_primary_tags(tags, tags_strategy.get("primary_tags", [])),
            "has_long_tail": self._check_long_tail_tags(tags),
            "tag_diversity": self._calculate_tag_diversity(tags),
            "improvements": []
        }
        
        recommended_range = tags_strategy.get("total_recommended", "10-15")
        min_tags = int(recommended_range.split("-")[0]) if "-" in str(recommended_range) else 10
        max_tags = int(recommended_range.split("-")[1]) if "-" in str(recommended_range) else 15
        
        if len(tags) < min_tags:
            analysis["improvements"].append(f"Add more tags (recommended: {recommended_range})")
        elif len(tags) > max_tags:
            analysis["improvements"].append(f"Reduce tags for focus (recommended: {recommended_range})")
        
        if not analysis["has_long_tail"]:
            analysis["improvements"].append("Add long-tail keyword phrases (3-4 words)")
        
        if analysis["tag_diversity"] < 0.7:
            analysis["improvements"].append("Diversify tags with broad and specific terms")
        
        return analysis
    
    def _calculate_overall_score(
        self, 
        title_analysis: Dict[str, Any], 
        desc_analysis: Dict[str, Any], 
        tags_analysis: Dict[str, Any]
    ) -> float:
        """Calculate overall SEO score"""
        
        title_score = (
            title_analysis["length_score"] * 0.3 +
            (1.0 if title_analysis["has_power_words"] else 0.5) * 0.2 +
            title_analysis["emotional_appeal"] * 0.2 +
            title_analysis["readability"] * 0.3
        )
        
        desc_score = (
            min(len(desc_analysis["current_description"]) / 200, 1.0) * 0.3 +
            (1.0 if desc_analysis["has_call_to_action"] else 0.5) * 0.2 +
            (1.0 if desc_analysis["has_timestamps"] else 0.7) * 0.2 +
            min(desc_analysis["hashtag_count"] / 5, 1.0) * 0.3
        )
        
        tags_score = (
            min(tags_analysis["tag_count"] / 12, 1.0) * 0.4 +
            (1.0 if tags_analysis["has_long_tail"] else 0.6) * 0.3 +
            tags_analysis["tag_diversity"] * 0.3
        )
        
        overall_score = (title_score * 0.4 + desc_score * 0.35 + tags_score * 0.25) * 100
        return round(overall_score, 1)
    
    def _generate_recommendations(
        self,
        title_analysis: Dict[str, Any],
        desc_analysis: Dict[str, Any],
        tags_analysis: Dict[str, Any],
        strategy: SEOStrategy
    ) -> List[Dict[str, Any]]:
        """Generate specific optimization recommendations"""
        
        recommendations = []
        
        # Title recommendations
        for improvement in title_analysis["improvements"]:
            recommendations.append({
                "type": "title",
                "priority": "high" if "power words" in improvement else "medium",
                "suggestion": improvement,
                "example": self._get_title_example(strategy),
                "expected_impact": "+15-25% CTR improvement"
            })
        
        # Description recommendations
        for improvement in desc_analysis["improvements"]:
            recommendations.append({
                "type": "description",
                "priority": "medium",
                "suggestion": improvement,
                "template": strategy.description_strategy.get("template", ""),
                "expected_impact": "+10-20% engagement boost"
            })
        
        # Tags recommendations
        for improvement in tags_analysis["improvements"]:
            recommendations.append({
                "type": "tags",
                "priority": "medium",
                "suggestion": improvement,
                "example_tags": strategy.tags_strategy.get("primary_tags", [])[:5],
                "expected_impact": "+5-15% discoverability"
            })
        
        return recommendations
    
    def _estimate_improvements(self, recommendations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Estimate expected improvements from recommendations"""
        
        high_priority_count = sum(1 for r in recommendations if r["priority"] == "high")
        medium_priority_count = sum(1 for r in recommendations if r["priority"] == "medium")
        
        estimated_ctr_lift = high_priority_count * 20 + medium_priority_count * 10
        estimated_engagement_lift = high_priority_count * 15 + medium_priority_count * 8
        estimated_discoverability = len(recommendations) * 12
        
        return {
            "estimated_ctr_improvement": f"+{min(estimated_ctr_lift, 50)}%",
            "estimated_engagement_boost": f"+{min(estimated_engagement_lift, 40)}%",
            "estimated_discoverability": f"+{min(estimated_discoverability, 60)}%",
            "implementation_difficulty": "Easy" if len(recommendations) <= 3 else "Medium",
            "time_to_implement": f"{len(recommendations) * 10}-{len(recommendations) * 15} minutes"
        }
    
    # Helper methods
    
    def _score_length(self, length: int, optimal_range: str) -> float:
        """Score title length against optimal range"""
        try:
            min_len, max_len = map(int, optimal_range.split("-")[0]), map(int, optimal_range.split("-")[1])
            if min_len <= length <= max_len:
                return 1.0
            elif abs(length - (min_len + max_len) / 2) <= 10:
                return 0.8
            else:
                return 0.5
        except:
            return 0.8 if 45 <= length <= 65 else 0.6
    
    def _check_power_words(self, title: str, power_words: List[str]) -> bool:
        """Check if title contains power words"""
        return any(word.lower() in title.lower() for word in power_words)
    
    def _analyze_keyword_placement(self, title: str) -> float:
        """Analyze keyword placement (mock implementation)"""
        words = title.split()
        if len(words) >= 3:
            # Check if important words are in first 3 positions
            return 0.9 if len(words[:3]) >= 2 else 0.7
        return 0.6
    
    def _analyze_readability(self, title: str) -> float:
        """Analyze title readability"""
        words = title.split()
        avg_word_length = sum(len(word) for word in words) / len(words) if words else 0
        
        # Optimal average word length: 4-6 characters
        if 4 <= avg_word_length <= 6:
            return 1.0
        elif 3 <= avg_word_length <= 7:
            return 0.8
        else:
            return 0.6
    
    def _analyze_emotional_appeal(self, title: str) -> float:
        """Analyze emotional appeal of title"""
        emotional_words = [
            "amazing", "incredible", "shocking", "unbelievable", "secret", "ultimate",
            "perfect", "best", "worst", "epic", "insane", "crazy", "must", "never"
        ]
        
        emotional_count = sum(1 for word in emotional_words if word in title.lower())
        return min(emotional_count / 2, 1.0)  # Cap at 1.0
    
    def _check_call_to_action(self, description: str) -> bool:
        """Check if description has call to action"""
        cta_phrases = ["subscribe", "like", "comment", "share", "hit the bell", "follow"]
        return any(phrase in description.lower() for phrase in cta_phrases)
    
    def _check_social_links(self, description: str) -> bool:
        """Check if description has social media links"""
        social_indicators = ["twitter", "instagram", "discord", "facebook", "tiktok", "http"]
        return any(indicator in description.lower() for indicator in social_indicators)
    
    def _calculate_keyword_density(self, description: str) -> float:
        """Calculate keyword density (mock implementation)"""
        if not description:
            return 0.0
        
        words = description.split()
        # Simple mock - in production would analyze actual keywords
        return min(len([w for w in words if len(w) > 4]) / len(words) * 100, 5.0) if words else 0.0
    
    def _check_primary_tags(self, tags: List[str], primary_tags: List[str]) -> bool:
        """Check if tags contain primary tags"""
        if not primary_tags:
            return True
        return any(primary_tag.lower() in ' '.join(tags).lower() for primary_tag in primary_tags)
    
    def _check_long_tail_tags(self, tags: List[str]) -> bool:
        """Check if tags contain long-tail keywords"""
        return any(len(tag.split()) >= 3 for tag in tags)
    
    def _calculate_tag_diversity(self, tags: List[str]) -> float:
        """Calculate tag diversity score"""
        if len(tags) <= 1:
            return 0.0
        
        # Simple diversity calculation based on unique first letters and lengths
        unique_starts = len(set(tag[0].lower() for tag in tags if tag))
        length_variety = len(set(len(tag.split()) for tag in tags))
        
        diversity_score = (unique_starts / len(tags) + length_variety / 4) / 2
        return min(diversity_score, 1.0)
    
    def _get_title_example(self, strategy: SEOStrategy) -> str:
        """Get example title based on strategy"""
        patterns = strategy.title_strategy.get("patterns", [])
        return patterns[0] if patterns else "Example Title with Power Words"


# Create service instance
seo_guide = SEOStrategyGuide()