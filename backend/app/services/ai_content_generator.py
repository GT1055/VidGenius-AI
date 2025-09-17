"""
VidGenius AI - AI Content Generator for A/B Testing
Generates optimized content variants using AI for comprehensive testing
"""

import asyncio
import json
import random
from datetime import datetime
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

# Import existing services
from app.services.sarvam_integration import sarvam_service
from app.services.podcast_seo_engine import podcast_seo_engine
from app.services.keyword_extraction_engine import keyword_extraction_engine

class ContentType(Enum):
    TITLE = "title"
    DESCRIPTION = "description"
    THUMBNAIL = "thumbnail"
    TAGS = "tags"
    HOOK = "hook"

class GenerationStrategy(Enum):
    CONSERVATIVE = "conservative"  # Small variations
    MODERATE = "moderate"         # Medium variations
    AGGRESSIVE = "aggressive"     # Large variations
    CREATIVE = "creative"         # Creative/experimental

@dataclass
class ContentVariant:
    """Generated content variant"""
    id: str
    type: ContentType
    content: str
    confidence_score: float
    generation_strategy: GenerationStrategy
    seo_score: Optional[float] = None
    predicted_performance: Optional[float] = None
    metadata: Optional[Dict[str, Any]] = None

class AIContentGenerator:
    """AI-powered content generator for A/B testing"""
    
    def __init__(self):
        self.title_templates = {
            "question": [
                "How to {topic}?",
                "Why {topic} Matters in 2024?",
                "What is {topic}? Complete Guide",
                "Is {topic} Worth It?"
            ],
            "listicle": [
                "{number} Best {topic} Tips",
                "Top {number} {topic} Strategies",
                "{number} {topic} Mistakes to Avoid",
                "{number} Proven {topic} Methods"
            ],
            "urgency": [
                "{topic} - Don't Make This Mistake!",
                "Urgent: {topic} Changes Everything",
                "Last Chance: {topic} Secret Revealed",
                "Breaking: New {topic} Discovery"
            ],
            "benefit": [
                "Get Better {topic} Results Fast",
                "Transform Your {topic} Today",
                "Master {topic} in Minutes",
                "Unlock {topic} Success"
            ]
        }
        
        self.description_templates = {
            "informative": "In this video, we'll explore {topic}. You'll learn {benefit1}, discover {benefit2}, and understand {benefit3}. Perfect for {audience}.",
            "story": "Join me as I share my journey with {topic}. From {challenge} to {success}, this story will show you {lesson}.",
            "tutorial": "Step-by-step guide to {topic}. We'll cover {step1}, {step2}, and {step3}. By the end, you'll be able to {outcome}.",
            "review": "Honest review of {topic}. After {timeframe} of testing, here's what I found: {finding1}, {finding2}, and {finding3}."
        }

    async def generate_title_variants(
        self,
        original_title: str,
        target_keywords: List[str],
        content_category: str = "general",
        num_variants: int = 3,
        strategy: GenerationStrategy = GenerationStrategy.MODERATE
    ) -> List[ContentVariant]:
        """Generate title variants for A/B testing"""
        
        try:
            variants = []
            
            # Extract key topics and themes
            topics = await self._extract_topics_from_title(original_title)
            primary_topic = topics[0] if topics else "content"
            
            # Generate variants using different approaches
            generation_methods = [
                self._generate_template_based_titles,
                self._generate_seo_optimized_titles,
                self._generate_emotional_hook_titles,
                self._generate_ai_creative_titles
            ]
            
            for i, method in enumerate(generation_methods[:num_variants]):
                try:
                    variant_content = await method(
                        original_title, primary_topic, target_keywords, strategy
                    )
                    
                    # Calculate confidence and SEO score
                    seo_score = await self._calculate_seo_score(variant_content, target_keywords)
                    confidence = await self._calculate_confidence_score(variant_content, original_title)
                    
                    variant = ContentVariant(
                        id=f"title_variant_{i+1}",
                        type=ContentType.TITLE,
                        content=variant_content,
                        confidence_score=confidence,
                        generation_strategy=strategy,
                        seo_score=seo_score,
                        predicted_performance=await self._predict_title_performance(variant_content),
                        metadata={
                            "generation_method": method.__name__,
                            "target_keywords": target_keywords,
                            "original_title": original_title
                        }
                    )
                    
                    variants.append(variant)
                    
                except Exception as e:
                    print(f"Error in title generation method {method.__name__}: {e}")
                    continue
            
            # Ensure we have the requested number of variants
            while len(variants) < num_variants:
                fallback_variant = await self._generate_fallback_title_variant(
                    original_title, len(variants) + 1, strategy
                )
                variants.append(fallback_variant)
            
            return variants[:num_variants]
            
        except Exception as e:
            return [await self._generate_fallback_title_variant(original_title, 1, strategy)]

    async def generate_description_variants(
        self,
        original_description: str,
        title: str,
        target_keywords: List[str],
        content_category: str = "general",
        num_variants: int = 3,
        strategy: GenerationStrategy = GenerationStrategy.MODERATE
    ) -> List[ContentVariant]:
        """Generate description variants for A/B testing"""
        
        try:
            variants = []
            
            # Analyze original description
            key_points = await self._extract_key_points(original_description)
            audience = await self._identify_target_audience(original_description, title)
            
            templates = list(self.description_templates.keys())
            
            for i in range(num_variants):
                template_key = templates[i % len(templates)]
                template = self.description_templates[template_key]
                
                # Generate variant based on template
                variant_content = await self._generate_description_from_template(
                    template, title, key_points, target_keywords, audience, strategy
                )
                
                # Calculate scores
                seo_score = await self._calculate_seo_score(variant_content, target_keywords)
                confidence = await self._calculate_confidence_score(variant_content, original_description)
                
                variant = ContentVariant(
                    id=f"desc_variant_{i+1}",
                    type=ContentType.DESCRIPTION,
                    content=variant_content,
                    confidence_score=confidence,
                    generation_strategy=strategy,
                    seo_score=seo_score,
                    predicted_performance=await self._predict_description_performance(variant_content),
                    metadata={
                        "template_used": template_key,
                        "key_points": key_points,
                        "target_audience": audience,
                        "target_keywords": target_keywords
                    }
                )
                
                variants.append(variant)
            
            return variants
            
        except Exception as e:
            return [await self._generate_fallback_description_variant(original_description, 1, strategy)]

    async def generate_tags_variants(
        self,
        original_tags: List[str],
        title: str,
        description: str,
        content_category: str = "general",
        num_variants: int = 3,
        strategy: GenerationStrategy = GenerationStrategy.MODERATE
    ) -> List[ContentVariant]:
        """Generate tag variants for A/B testing"""
        
        try:
            variants = []
            
            # Extract keywords from content
            content_text = f"{title} {description}"
            extracted_keywords = await keyword_extraction_engine.extract_keywords(content_text)
            
            # Get trending tags for category
            trending_tags = await self._get_trending_tags(content_category)
            
            # Generate different tag strategies
            strategies = [
                self._generate_high_volume_tags,
                self._generate_niche_specific_tags,
                self._generate_trending_tags,
                self._generate_long_tail_tags
            ]
            
            for i, tag_strategy in enumerate(strategies[:num_variants]):
                variant_tags = await tag_strategy(
                    original_tags, extracted_keywords.get("keywords", []), 
                    trending_tags, content_category
                )
                
                # Format as tag string
                tag_content = ", ".join(variant_tags[:15])  # Limit to 15 tags
                
                variant = ContentVariant(
                    id=f"tags_variant_{i+1}",
                    type=ContentType.TAGS,
                    content=tag_content,
                    confidence_score=await self._calculate_tag_confidence(variant_tags, original_tags),
                    generation_strategy=strategy,
                    seo_score=await self._calculate_tag_seo_score(variant_tags),
                    predicted_performance=await self._predict_tag_performance(variant_tags),
                    metadata={
                        "strategy_used": tag_strategy.__name__,
                        "tag_count": len(variant_tags),
                        "trending_tags_included": len([t for t in variant_tags if t in trending_tags])
                    }
                )
                
                variants.append(variant)
            
            return variants
            
        except Exception as e:
            return [await self._generate_fallback_tags_variant(original_tags, 1, strategy)]

    async def generate_hook_variants(
        self,
        title: str,
        content_category: str = "general",
        num_variants: int = 3,
        strategy: GenerationStrategy = GenerationStrategy.MODERATE
    ) -> List[ContentVariant]:
        """Generate opening hook variants for video content"""
        
        try:
            variants = []
            
            hook_strategies = [
                "question",
                "shocking_stat",
                "story_opening",
                "direct_benefit",
                "controversy",
                "curiosity_gap"
            ]
            
            for i in range(num_variants):
                hook_strategy = hook_strategies[i % len(hook_strategies)]
                
                variant_content = await self._generate_hook_by_strategy(
                    title, hook_strategy, content_category, strategy
                )
                
                variant = ContentVariant(
                    id=f"hook_variant_{i+1}",
                    type=ContentType.HOOK,
                    content=variant_content,
                    confidence_score=await self._calculate_hook_confidence(variant_content, title),
                    generation_strategy=strategy,
                    predicted_performance=await self._predict_hook_performance(variant_content),
                    metadata={
                        "hook_strategy": hook_strategy,
                        "title": title,
                        "content_category": content_category
                    }
                )
                
                variants.append(variant)
            
            return variants
            
        except Exception as e:
            return [await self._generate_fallback_hook_variant(title, 1, strategy)]

    # Helper methods for title generation
    async def _generate_template_based_titles(
        self, original_title: str, topic: str, keywords: List[str], strategy: GenerationStrategy
    ) -> str:
        """Generate titles based on proven templates"""
        
        template_categories = list(self.title_templates.keys())
        selected_category = random.choice(template_categories)
        templates = self.title_templates[selected_category]
        
        template = random.choice(templates)
        
        # Replace placeholders
        if "{topic}" in template:
            template = template.replace("{topic}", topic)
        if "{number}" in template:
            number = random.choice(["5", "7", "10", "15", "20"])
            template = template.replace("{number}", number)
        
        # Add primary keyword if not present
        if keywords and not any(kw.lower() in template.lower() for kw in keywords):
            template = f"{template} | {keywords[0]}"
        
        return template

    async def _generate_seo_optimized_titles(
        self, original_title: str, topic: str, keywords: List[str], strategy: GenerationStrategy
    ) -> str:
        """Generate SEO-optimized titles"""
        
        if not keywords:
            return f"Complete Guide to {topic} - Everything You Need to Know"
        
        primary_keyword = keywords[0]
        secondary_keywords = keywords[1:3] if len(keywords) > 1 else []
        
        seo_patterns = [
            f"{primary_keyword}: Complete Guide for Beginners",
            f"How to {primary_keyword} - Step by Step Tutorial",
            f"{primary_keyword} Tips That Actually Work",
            f"Master {primary_keyword} - Pro Secrets Revealed"
        ]
        
        base_title = random.choice(seo_patterns)
        
        # Add secondary keyword if space allows
        if secondary_keywords and len(base_title) < 50:
            base_title += f" + {secondary_keywords[0]}"
        
        return base_title

    async def _generate_emotional_hook_titles(
        self, original_title: str, topic: str, keywords: List[str], strategy: GenerationStrategy
    ) -> str:
        """Generate emotionally engaging titles"""
        
        emotional_triggers = [
            "Secret", "Shocking", "Amazing", "Incredible", "Proven", 
            "Powerful", "Ultimate", "Essential", "Game-Changing"
        ]
        
        power_words = [
            "Transform", "Master", "Dominate", "Unlock", "Discover", 
            "Reveal", "Expose", "Breakthrough"
        ]
        
        trigger = random.choice(emotional_triggers)
        power_word = random.choice(power_words)
        
        patterns = [
            f"{trigger} {topic} Strategy That Changed Everything",
            f"{power_word} the {trigger} of {topic}",
            f"This {topic} {trigger} Will Blow Your Mind",
            f"{power_word} {topic} Like a Pro - {trigger} Method"
        ]
        
        return random.choice(patterns)

    async def _generate_ai_creative_titles(
        self, original_title: str, topic: str, keywords: List[str], strategy: GenerationStrategy
    ) -> str:
        """Generate creative titles using AI"""
        
        try:
            # Use Sarvam AI for creative title generation
            prompt = f"""Generate a creative, engaging YouTube title for content about '{topic}'.
            Original title: {original_title}
            Target keywords: {', '.join(keywords[:3])}
            
            Requirements:
            - Keep under 60 characters
            - Include primary keyword: {keywords[0] if keywords else topic}
            - Make it click-worthy but not clickbait
            - Target Indian audience
            
            Generate only the title, nothing else."""
            
            ai_result = await sarvam_service.generate_text(prompt)
            
            if ai_result.get("success") and ai_result.get("generated_text"):
                return ai_result["generated_text"].strip()
            else:
                # Fallback to template if AI fails
                return f"Ultimate {topic} Guide - {keywords[0] if keywords else 'Expert Tips'}"
                
        except Exception as e:
            return f"Complete {topic} Tutorial - Professional Tips"

    # Helper methods for other content types
    async def _generate_description_from_template(
        self, template: str, title: str, key_points: List[str], 
        keywords: List[str], audience: str, strategy: GenerationStrategy
    ) -> str:
        """Generate description from template"""
        
        # Extract topic from title
        topic = title.split("-")[0].split(":")[0].strip()
        
        # Fill template placeholders
        replacements = {
            "{topic}": topic,
            "{benefit1}": key_points[0] if len(key_points) > 0 else f"improve your {topic} skills",
            "{benefit2}": key_points[1] if len(key_points) > 1 else f"avoid common {topic} mistakes", 
            "{benefit3}": key_points[2] if len(key_points) > 2 else f"master {topic} techniques",
            "{audience}": audience,
            "{challenge}": f"struggling with {topic}",
            "{success}": f"mastering {topic}",
            "{lesson}": f"key {topic} insights",
            "{step1}": "setup and preparation",
            "{step2}": "implementation process", 
            "{step3}": "optimization and results",
            "{outcome}": f"excel at {topic}",
            "{timeframe}": "6 months",
            "{finding1}": f"{topic} works best when",
            "{finding2}": f"avoid these {topic} pitfalls",
            "{finding3}": f"surprising {topic} benefits"
        }
        
        description = template
        for placeholder, replacement in replacements.items():
            description = description.replace(placeholder, replacement)
        
        # Add SEO keywords naturally
        if keywords:
            description += f"\n\nKey topics covered: {', '.join(keywords[:5])}"
        
        # Add call to action
        description += "\n\n👍 Like this video if it helped you!\n🔔 Subscribe for more content like this!"
        
        return description

    # Scoring and prediction methods
    async def _calculate_seo_score(self, content: str, keywords: List[str]) -> float:
        """Calculate SEO score for content"""
        
        if not keywords:
            return 0.5
        
        score = 0.0
        content_lower = content.lower()
        
        # Keyword presence (40% of score)
        keyword_score = 0
        for keyword in keywords[:5]:  # Check top 5 keywords
            if keyword.lower() in content_lower:
                keyword_score += 1
        keyword_score = min(keyword_score / len(keywords[:5]), 1.0) * 0.4
        
        # Content length (20% of score)
        ideal_lengths = {
            "title": (40, 60),
            "description": (100, 200),
            "tags": (50, 150)
        }
        
        length_score = 0.2  # Default
        content_len = len(content)
        for content_type, (min_len, max_len) in ideal_lengths.items():
            if min_len <= content_len <= max_len:
                length_score = 0.2
                break
        
        # Readability (20% of score)
        readability_score = min(1.0 - (content.count(',') + content.count('.')) / len(content.split()), 1.0) * 0.2
        
        # Engagement potential (20% of score)
        engagement_words = ["how", "why", "what", "best", "top", "guide", "tips", "secrets"]
        engagement_score = min(sum(1 for word in engagement_words if word in content_lower) / 5, 1.0) * 0.2
        
        return min(keyword_score + length_score + readability_score + engagement_score, 1.0)

    async def _calculate_confidence_score(self, generated_content: str, original_content: str) -> float:
        """Calculate confidence score for generated content"""
        
        # Length similarity (25% of score)
        len_ratio = min(len(generated_content), len(original_content)) / max(len(generated_content), len(original_content))
        length_score = len_ratio * 0.25
        
        # Word overlap (25% of score)
        gen_words = set(generated_content.lower().split())
        orig_words = set(original_content.lower().split())
        
        if len(orig_words) > 0:
            overlap_score = len(gen_words & orig_words) / len(orig_words | gen_words) * 0.25
        else:
            overlap_score = 0.25
        
        # Quality indicators (50% of score)
        quality_indicators = [
            len(generated_content) > 10,  # Minimum length
            any(char.isupper() for char in generated_content),  # Has capitalization
            not generated_content.endswith('...'),  # Complete content
            len(generated_content.split()) > 3  # Multiple words
        ]
        quality_score = sum(quality_indicators) / len(quality_indicators) * 0.5
        
        return min(length_score + overlap_score + quality_score, 1.0)

    async def _predict_title_performance(self, title: str) -> float:
        """Predict title performance based on historical patterns"""
        
        performance_factors = {
            "length": 0.0,
            "keywords": 0.0,
            "emotional_triggers": 0.0,
            "numbers": 0.0,
            "questions": 0.0
        }
        
        title_lower = title.lower()
        title_len = len(title)
        
        # Optimal length scoring
        if 40 <= title_len <= 60:
            performance_factors["length"] = 0.9
        elif 30 <= title_len <= 70:
            performance_factors["length"] = 0.7
        else:
            performance_factors["length"] = 0.5
        
        # Emotional triggers
        triggers = ["secret", "shocking", "amazing", "ultimate", "proven", "best", "top"]
        performance_factors["emotional_triggers"] = min(
            sum(1 for trigger in triggers if trigger in title_lower) / 3, 1.0
        )
        
        # Numbers presence
        performance_factors["numbers"] = 0.8 if any(char.isdigit() for char in title) else 0.3
        
        # Question format
        performance_factors["questions"] = 0.7 if title.endswith('?') else 0.4
        
        # Keywords (assume good if longer than 20 chars)
        performance_factors["keywords"] = 0.8 if title_len > 20 else 0.6
        
        # Weighted average
        weights = {"length": 0.2, "keywords": 0.3, "emotional_triggers": 0.2, "numbers": 0.15, "questions": 0.15}
        predicted_score = sum(performance_factors[factor] * weights[factor] for factor in weights)
        
        return min(predicted_score, 1.0)

    # Fallback generation methods
    async def _generate_fallback_title_variant(
        self, original_title: str, variant_num: int, strategy: GenerationStrategy
    ) -> ContentVariant:
        """Generate fallback title variant"""
        
        fallback_content = f"{original_title} - Enhanced Version {variant_num}"
        
        return ContentVariant(
            id=f"title_variant_{variant_num}",
            type=ContentType.TITLE,
            content=fallback_content,
            confidence_score=0.6,
            generation_strategy=strategy,
            seo_score=0.5,
            predicted_performance=0.6,
            metadata={"generation_method": "fallback", "original_title": original_title}
        )

    # Additional helper methods (simplified for space)
    async def _extract_topics_from_title(self, title: str) -> List[str]:
        """Extract main topics from title"""
        # Simplified topic extraction
        words = title.lower().split()
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        topics = [word for word in words if word not in stop_words and len(word) > 3]
        return topics[:3]  # Return top 3 topics

    async def _extract_key_points(self, description: str) -> List[str]:
        """Extract key points from description"""
        sentences = description.split('.')
        return [sentence.strip() for sentence in sentences[:3] if sentence.strip()]

    async def _identify_target_audience(self, description: str, title: str) -> str:
        """Identify target audience"""
        content = f"{title} {description}".lower()
        
        if any(word in content for word in ['beginner', 'start', 'basic', 'intro']):
            return "beginners"
        elif any(word in content for word in ['advanced', 'expert', 'pro', 'master']):
            return "experts"
        else:
            return "everyone"

    # Tag generation methods
    async def _generate_high_volume_tags(self, original_tags, keywords, trending_tags, category):
        """Generate high search volume tags"""
        high_volume_tags = ["tutorial", "guide", "how to", "tips", "best", "top", "2024"]
        return list(set(original_tags[:5] + keywords[:5] + high_volume_tags))[:12]

    async def _generate_niche_specific_tags(self, original_tags, keywords, trending_tags, category):
        """Generate niche-specific tags"""
        niche_tags = {
            "tech": ["programming", "software", "coding", "development"],
            "business": ["entrepreneur", "startup", "marketing", "strategy"],
            "education": ["learning", "study", "exam", "course"]
        }
        return list(set(original_tags[:5] + niche_tags.get(category, keywords)[:5]))[:12]

    async def _generate_trending_tags(self, original_tags, keywords, trending_tags, category):
        """Generate trending tags"""
        return list(set(trending_tags[:8] + original_tags[:4]))[:12]

    async def _generate_long_tail_tags(self, original_tags, keywords, trending_tags, category):
        """Generate long-tail keyword tags"""
        long_tail = [f"{kw} tutorial" for kw in keywords[:3]] + [f"{kw} guide" for kw in keywords[:3]]
        return list(set(original_tags[:6] + long_tail))[:12]

    async def _get_trending_tags(self, category: str) -> List[str]:
        """Get trending tags for category"""
        trending_by_category = {
            "tech": ["AI", "machine learning", "python", "javascript", "react"],
            "business": ["digital marketing", "SEO", "social media", "entrepreneurship"],
            "education": ["online learning", "skill development", "career", "productivity"],
            "general": ["2024", "trending", "viral", "popular", "new"]
        }
        return trending_by_category.get(category, trending_by_category["general"])

    # Additional scoring methods
    async def _calculate_tag_confidence(self, variant_tags: List[str], original_tags: List[str]) -> float:
        """Calculate confidence score for tag variants"""
        if not original_tags:
            return 0.7
        
        overlap = len(set(variant_tags) & set(original_tags))
        total = len(set(variant_tags) | set(original_tags))
        return min(0.3 + (overlap / total) * 0.7, 1.0)

    async def _calculate_tag_seo_score(self, tags: List[str]) -> float:
        """Calculate SEO score for tags"""
        high_value_tags = ["tutorial", "guide", "tips", "how to", "best", "top", "2024"]
        score = sum(1 for tag in tags if any(hv in tag.lower() for hv in high_value_tags))
        return min(score / len(tags), 1.0)

    async def _predict_tag_performance(self, tags: List[str]) -> float:
        """Predict tag performance"""
        # Simplified prediction based on tag characteristics
        return min(0.5 + len(tags) * 0.05, 1.0)

    # Hook generation methods
    async def _generate_hook_by_strategy(self, title: str, strategy: str, category: str, gen_strategy: GenerationStrategy) -> str:
        """Generate hook by strategy"""
        topic = title.split()[0] if title else "this"
        
        hooks = {
            "question": f"Have you ever wondered why {topic} seems so difficult?",
            "shocking_stat": f"Did you know that 90% of people get {topic} completely wrong?",
            "story_opening": f"Last week, I discovered something about {topic} that changed everything...",
            "direct_benefit": f"In the next 5 minutes, you'll learn how to master {topic}",
            "controversy": f"Everyone says {topic} is impossible, but I'm about to prove them wrong",
            "curiosity_gap": f"There's something about {topic} that most people don't know..."
        }
        
        return hooks.get(strategy, f"Let's dive into {topic} and discover something amazing")

    async def _calculate_hook_confidence(self, hook: str, title: str) -> float:
        """Calculate confidence score for hook"""
        # Simplified confidence calculation
        relevance_words = set(title.lower().split()) & set(hook.lower().split())
        return min(0.5 + len(relevance_words) * 0.1, 1.0)

    async def _predict_hook_performance(self, hook: str) -> float:
        """Predict hook performance"""
        engagement_indicators = ["you", "discover", "secret", "amazing", "wrong", "?"]
        score = sum(1 for indicator in engagement_indicators if indicator in hook.lower())
        return min(0.4 + score * 0.1, 1.0)

    # Additional fallback methods
    async def _generate_fallback_description_variant(self, original: str, variant_num: int, strategy: GenerationStrategy) -> ContentVariant:
        """Generate fallback description variant"""
        content = f"{original}\n\nVariation {variant_num}: Enhanced with additional insights and improved structure."
        
        return ContentVariant(
            id=f"desc_variant_{variant_num}",
            type=ContentType.DESCRIPTION,
            content=content,
            confidence_score=0.6,
            generation_strategy=strategy,
            seo_score=0.5,
            predicted_performance=0.6
        )

    async def _generate_fallback_tags_variant(self, original_tags: List[str], variant_num: int, strategy: GenerationStrategy) -> ContentVariant:
        """Generate fallback tags variant"""
        additional_tags = ["enhanced", "improved", "optimized", f"variant{variant_num}"]
        content = ", ".join(original_tags + additional_tags)
        
        return ContentVariant(
            id=f"tags_variant_{variant_num}",
            type=ContentType.TAGS,
            content=content,
            confidence_score=0.6,
            generation_strategy=strategy,
            seo_score=0.5,
            predicted_performance=0.6
        )

    async def _generate_fallback_hook_variant(self, title: str, variant_num: int, strategy: GenerationStrategy) -> ContentVariant:
        """Generate fallback hook variant"""
        content = f"Welcome back! Today we're exploring {title} in a whole new way."
        
        return ContentVariant(
            id=f"hook_variant_{variant_num}",
            type=ContentType.HOOK,
            content=content,
            confidence_score=0.6,
            generation_strategy=strategy,
            predicted_performance=0.6
        )


# Global instance
ai_content_generator = AIContentGenerator()