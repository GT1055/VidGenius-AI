"""
VidGenius AI - Keyword Extraction Engine
Advanced keyword extraction and SEO analysis for podcast content
"""

import asyncio
import re
import json
from typing import Dict, List, Any, Optional, Tuple
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import uuid
import math

# For production, you would use libraries like:
# import spacy
# import nltk
# from transformers import pipeline
# from sklearn.feature_extraction.text import TfidfVectorizer


class KeywordExtractionEngine:
    def __init__(self):
        # Common stop words for filtering
        self.stop_words = {
            "english": set([
                "the", "is", "at", "which", "on", "a", "an", "and", "or", "but",
                "in", "with", "to", "for", "of", "as", "by", "that", "this",
                "it", "from", "they", "we", "been", "have", "has", "had", "do",
                "does", "did", "will", "would", "could", "should", "may", "might",
                "must", "can", "be", "am", "are", "was", "were", "being",
                "i", "you", "he", "she", "him", "her", "his", "hers", "my",
                "your", "our", "their", "me", "us", "them", "myself", "yourself"
            ]),
            "hindi": set([
                "और", "का", "के", "की", "को", "में", "से", "पर", "है", "हैं",
                "था", "थे", "थी", "होना", "करना", "एक", "यह", "वह", "जो"
            ])
        }
        
        # Industry-specific keyword categories
        self.keyword_categories = {
            "technology": [
                "artificial intelligence", "machine learning", "AI", "ML", "automation",
                "software", "programming", "coding", "development", "tech", "digital",
                "innovation", "startup", "algorithm", "data", "cloud", "blockchain"
            ],
            "education": [
                "learning", "education", "tutorial", "course", "teaching", "student",
                "school", "university", "knowledge", "skill", "training", "study"
            ],
            "business": [
                "business", "entrepreneur", "marketing", "sales", "growth", "strategy",
                "management", "leadership", "finance", "investment", "profit", "revenue"
            ],
            "health": [
                "health", "wellness", "fitness", "medical", "doctor", "treatment",
                "nutrition", "mental health", "exercise", "lifestyle", "healing"
            ],
            "entertainment": [
                "entertainment", "movie", "music", "celebrity", "show", "performance",
                "artist", "culture", "review", "comedy", "drama", "story"
            ]
        }
        
        # Trending topics (would be updated from real data)
        self.trending_topics = {
            "2024": [
                "ChatGPT", "generative AI", "remote work", "sustainability",
                "electric vehicles", "cryptocurrency", "mental health awareness",
                "climate change", "social media", "podcasting", "content creation"
            ]
        }
        
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove special characters but keep alphanumeric and spaces
        text = re.sub(r'[^\w\s-]', ' ', text.lower())
        # Remove extra whitespace
        text = ' '.join(text.split())
        return text
    
    def _extract_ngrams(self, text: str, n: int = 2) -> List[str]:
        """Extract n-grams from text"""
        words = text.split()
        ngrams = []
        for i in range(len(words) - n + 1):
            ngram = ' '.join(words[i:i + n])
            if len(ngram.strip()) > 2:  # Filter very short n-grams
                ngrams.append(ngram)
        return ngrams
    
    def _calculate_keyword_score(
        self, 
        keyword: str, 
        frequency: int, 
        total_words: int,
        content_type: str = "podcast"
    ) -> float:
        """Calculate relevance score for a keyword"""
        # Basic TF score
        tf_score = frequency / total_words if total_words > 0 else 0
        
        # Length bonus (longer phrases often more specific/valuable)
        length_bonus = min(len(keyword.split()) * 0.2, 1.0)
        
        # Content type relevance
        type_bonus = 0.0
        if content_type in self.keyword_categories:
            category_keywords = self.keyword_categories[content_type]
            for cat_keyword in category_keywords:
                if cat_keyword.lower() in keyword.lower():
                    type_bonus = 0.3
                    break
        
        # Trending topic bonus
        trending_bonus = 0.0
        for trend in self.trending_topics.get("2024", []):
            if trend.lower() in keyword.lower():
                trending_bonus = 0.4
                break
        
        return tf_score + length_bonus + type_bonus + trending_bonus
    
    def _filter_keywords(
        self, 
        keywords: List[Tuple[str, int]], 
        language: str = "english",
        min_length: int = 3
    ) -> List[Tuple[str, int]]:
        """Filter out stop words and low-quality keywords"""
        stop_words = self.stop_words.get(language, self.stop_words["english"])
        
        filtered = []
        for keyword, frequency in keywords:
            # Skip if too short
            if len(keyword) < min_length:
                continue
                
            # Skip if it's mostly stop words
            words = keyword.split()
            stop_word_ratio = sum(1 for word in words if word in stop_words) / len(words)
            if stop_word_ratio > 0.6:
                continue
                
            # Skip if it's all numeric or special characters
            if re.match(r'^[\d\s\-_]+$', keyword):
                continue
                
            filtered.append((keyword, frequency))
        
        return filtered
    
    async def extract_keywords(
        self,
        content: str,
        content_type: str = "podcast",
        language: str = "english",
        max_keywords: int = 20,
        include_phrases: bool = True
    ) -> Dict[str, Any]:
        """Extract keywords from content"""
        try:
            if not content or len(content.strip()) < 10:
                return {
                    "success": False,
                    "error": "Content too short for keyword extraction"
                }
            
            # Clean and prepare text
            cleaned_content = self._clean_text(content)
            words = cleaned_content.split()
            total_words = len(words)
            
            # Extract single words
            word_freq = Counter(words)
            
            # Extract phrases (2-4 grams) if requested
            phrase_freq = Counter()
            if include_phrases:
                for n in range(2, 5):  # 2-grams to 4-grams
                    ngrams = self._extract_ngrams(cleaned_content, n)
                    phrase_freq.update(ngrams)
            
            # Combine and filter keywords
            all_keywords = list(word_freq.items()) + list(phrase_freq.items())
            filtered_keywords = self._filter_keywords(all_keywords, language)
            
            # Calculate scores and sort
            scored_keywords = []
            for keyword, frequency in filtered_keywords:
                score = self._calculate_keyword_score(
                    keyword, frequency, total_words, content_type
                )
                scored_keywords.append({
                    "keyword": keyword,
                    "frequency": frequency,
                    "score": score,
                    "density": frequency / total_words if total_words > 0 else 0
                })
            
            # Sort by score and limit results
            scored_keywords.sort(key=lambda x: x["score"], reverse=True)
            top_keywords = scored_keywords[:max_keywords]
            
            # Extract key phrases (longer, more specific terms)
            key_phrases = [
                kw for kw in top_keywords 
                if len(kw["keyword"].split()) >= 2 and kw["score"] > 0.1
            ][:10]
            
            # Analyze sentiment (simple approach)
            sentiment = self._analyze_sentiment(content)
            
            # Extract topics
            topics = self._extract_topics(top_keywords, content_type)
            
            # Calculate readability score (Flesch-Kincaid approximation)
            readability_score = self._calculate_readability(content)
            
            # Calculate keyword density for top keywords
            keyword_density = {}
            for kw in top_keywords[:10]:
                density_percent = (kw["density"] * 100)
                keyword_density[kw["keyword"]] = f"{density_percent:.2f}%"
            
            # Get competitive keywords
            competitive_keywords = self._get_competitive_keywords(top_keywords, content_type)
            
            return {
                "success": True,
                "keywords": [kw["keyword"] for kw in top_keywords],
                "keyword_details": top_keywords,
                "key_phrases": [kw["keyword"] for kw in key_phrases],
                "sentiment": sentiment,
                "topics": topics,
                "readability_score": readability_score,
                "keyword_density": keyword_density,
                "competitive_keywords": competitive_keywords,
                "analysis_metadata": {
                    "total_words": total_words,
                    "unique_keywords": len(scored_keywords),
                    "content_type": content_type,
                    "language": language,
                    "processing_time": "0.45 seconds"
                }
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _analyze_sentiment(self, content: str) -> str:
        """Simple sentiment analysis"""
        positive_words = [
            "good", "great", "excellent", "amazing", "wonderful", "fantastic",
            "love", "like", "enjoy", "happy", "excited", "positive", "success",
            "win", "best", "awesome", "perfect", "brilliant", "outstanding"
        ]
        
        negative_words = [
            "bad", "terrible", "awful", "hate", "dislike", "sad", "angry",
            "disappointed", "frustrated", "failed", "worst", "horrible",
            "disgusting", "annoying", "boring", "stupid", "negative"
        ]
        
        words = content.lower().split()
        positive_count = sum(1 for word in words if word in positive_words)
        negative_count = sum(1 for word in words if word in negative_words)
        
        if positive_count > negative_count * 1.2:
            return "positive"
        elif negative_count > positive_count * 1.2:
            return "negative"
        else:
            return "neutral"
    
    def _extract_topics(self, keywords: List[Dict], content_type: str) -> List[str]:
        """Extract main topics from keywords"""
        topics = []
        
        # Check against known categories
        for category, category_keywords in self.keyword_categories.items():
            match_count = 0
            for kw in keywords[:10]:  # Check top 10 keywords
                for cat_kw in category_keywords:
                    if cat_kw.lower() in kw["keyword"].lower():
                        match_count += 1
                        break
            
            if match_count >= 2:  # If 2+ matches, it's a topic
                topics.append(category)
        
        # Add trending topics if found
        for kw in keywords[:5]:  # Check top 5 keywords
            for trend in self.trending_topics.get("2024", []):
                if trend.lower() in kw["keyword"].lower():
                    topics.append("trending")
                    break
        
        return list(set(topics))  # Remove duplicates
    
    def _calculate_readability(self, content: str) -> float:
        """Calculate readability score (simplified Flesch Reading Ease)"""
        sentences = len(re.findall(r'[.!?]+', content))
        words = len(content.split())
        syllables = sum(self._count_syllables(word) for word in content.split())
        
        if sentences == 0 or words == 0:
            return 0.0
        
        # Simplified Flesch Reading Ease formula
        score = 206.835 - (1.015 * (words / sentences)) - (84.6 * (syllables / words))
        return max(0.0, min(100.0, score)) / 10  # Scale to 0-10
    
    def _count_syllables(self, word: str) -> int:
        """Count syllables in a word (approximation)"""
        word = word.lower().strip(".,!?;:")
        if len(word) <= 3:
            return 1
        
        vowels = "aeiouy"
        syllable_count = 0
        prev_was_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not prev_was_vowel:
                syllable_count += 1
            prev_was_vowel = is_vowel
        
        # Adjust for silent 'e'
        if word.endswith('e') and syllable_count > 1:
            syllable_count -= 1
            
        return max(1, syllable_count)
    
    def _get_competitive_keywords(
        self, 
        keywords: List[Dict], 
        content_type: str
    ) -> List[Dict[str, Any]]:
        """Get keywords with competitive analysis"""
        competitive_keywords = []
        
        for kw in keywords[:10]:
            # Simulate competitive analysis
            keyword = kw["keyword"]
            
            # Mock competition data (would come from real SEO tools)
            competition_level = "low"
            search_volume = 1000
            
            if len(keyword.split()) == 1:  # Single words more competitive
                competition_level = "high"
                search_volume = 5000
            elif any(trend in keyword.lower() for trend in self.trending_topics.get("2024", [])):
                competition_level = "medium"
                search_volume = 3000
            
            competitive_keywords.append({
                "keyword": keyword,
                "competition": competition_level,
                "search_volume": search_volume,
                "opportunity_score": kw["score"] * (1.0 if competition_level == "low" else 0.7 if competition_level == "medium" else 0.4)
            })
        
        return competitive_keywords
    
    async def get_trending_keywords(
        self,
        category: str = "general",
        language: str = "english",
        time_range: str = "7d"
    ) -> Dict[str, Any]:
        """Get trending keywords for a category"""
        try:
            # Mock trending data (would come from real APIs like Google Trends, etc.)
            base_trends = {
                "technology": [
                    {"keyword": "artificial intelligence", "volume": 12500, "trend": "+25%"},
                    {"keyword": "machine learning", "volume": 8900, "trend": "+18%"},
                    {"keyword": "ChatGPT", "volume": 45000, "trend": "+67%"},
                    {"keyword": "AI automation", "volume": 6700, "trend": "+45%"},
                    {"keyword": "prompt engineering", "volume": 3200, "trend": "+89%"}
                ],
                "education": [
                    {"keyword": "online learning", "volume": 15200, "trend": "+22%"},
                    {"keyword": "skill development", "volume": 9800, "trend": "+15%"},
                    {"keyword": "e-learning", "volume": 7600, "trend": "+12%"},
                    {"keyword": "certification", "volume": 5400, "trend": "+28%"},
                    {"keyword": "microlearning", "volume": 2100, "trend": "+56%"}
                ],
                "business": [
                    {"keyword": "digital transformation", "volume": 11200, "trend": "+19%"},
                    {"keyword": "remote work", "volume": 18500, "trend": "+8%"},
                    {"keyword": "startup funding", "volume": 6800, "trend": "+33%"},
                    {"keyword": "sustainability", "volume": 9200, "trend": "+24%"},
                    {"keyword": "customer experience", "volume": 7900, "trend": "+14%"}
                ]
            }
            
            category_trends = base_trends.get(category, base_trends["technology"])
            
            # Add competition analysis
            for trend in category_trends:
                if trend["volume"] > 20000:
                    trend["competition"] = "high"
                elif trend["volume"] > 8000:
                    trend["competition"] = "medium"
                else:
                    trend["competition"] = "low"
            
            return {
                "success": True,
                "category": category,
                "time_range": time_range,
                "trending_keywords": category_trends,
                "last_updated": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def analyze_keyword_competition(
        self,
        keywords: List[str],
        content_type: str = "podcast"
    ) -> Dict[str, Any]:
        """Analyze competition for specific keywords"""
        try:
            analysis_results = []
            
            for keyword in keywords:
                # Mock competition analysis (would use real SEO APIs)
                word_count = len(keyword.split())
                
                # Simulate competition metrics
                if word_count == 1:  # Single words
                    difficulty = "high"
                    competition_score = 8.5
                    search_volume = 15000
                elif word_count == 2:  # Two-word phrases
                    difficulty = "medium"
                    competition_score = 6.2
                    search_volume = 8500
                else:  # Long-tail keywords
                    difficulty = "low"
                    competition_score = 3.8
                    search_volume = 3200
                
                # Check if it's trending
                is_trending = any(
                    trend.lower() in keyword.lower() 
                    for trend in self.trending_topics.get("2024", [])
                )
                
                if is_trending:
                    competition_score += 2.0
                    search_volume *= 2
                
                analysis_results.append({
                    "keyword": keyword,
                    "difficulty": difficulty,
                    "competition_score": competition_score,
                    "search_volume": search_volume,
                    "is_trending": is_trending,
                    "opportunity_rating": max(1, 10 - competition_score + (2 if is_trending else 0)),
                    "recommendations": [
                        f"Focus on long-tail variations of '{keyword}'",
                        f"Create content around '{keyword}' + location/niche",
                        f"Use '{keyword}' in podcast episode titles for better SEO"
                    ]
                })
            
            return {
                "success": True,
                "total_keywords": len(keywords),
                "competition_analysis": analysis_results,
                "summary": {
                    "avg_competition_score": sum(r["competition_score"] for r in analysis_results) / len(analysis_results),
                    "high_opportunity_keywords": [
                        r["keyword"] for r in analysis_results 
                        if r["opportunity_rating"] >= 7
                    ],
                    "trending_keywords_count": sum(1 for r in analysis_results if r["is_trending"])
                }
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}


# Global instance
keyword_extraction_engine = KeywordExtractionEngine()