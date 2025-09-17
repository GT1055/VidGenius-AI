"""
VidGenius AI - Predictive Performance Models
ML-powered prediction engine for video performance forecasting
"""

import asyncio
import json
import math
import random
from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from app.core.config import settings

@dataclass
class PredictionResult:
    platform: str
    timeframe: str
    predicted_views: int
    predicted_engagement: float
    confidence_score: float
    factors: List[str]
    optimization_suggestions: List[str]

@dataclass
class VideoFeatures:
    title_length: int
    title_words: int
    has_numbers: bool
    has_questions: bool
    description_length: int
    tag_count: int
    thumbnail_score: float
    upload_time_score: float
    genre_relevance: float
    trending_keywords_score: float
    seasonal_factor: float
    channel_authority: float

class MusicPerformancePrediction:
    """Advanced ML models for music video performance prediction"""
    
    def __init__(self):
        self.models = {
            'youtube_views': YouTubeViewPredictionModel(),
            'spotify_streams': SpotifyStreamPredictionModel(),
            'cross_platform_growth': CrossPlatformGrowthModel(),
            'viral_potential': ViralPotentialModel()
        }
    
    async def predict_release_performance(self, release_data: Dict[str, Any]) -> Dict[str, Any]:
        """Predict performance across all platforms before release"""
        
        features = self.extract_features(release_data)
        predictions = {}
        
        for platform, model in self.models.items():
            try:
                prediction = await model.predict(features)
                confidence = model.get_confidence_score(features)
                
                predictions[platform] = {
                    'predicted_performance': prediction,
                    'confidence_score': confidence,
                    'optimization_suggestions': model.get_optimization_tips(features),
                    'expected_timeline': model.predict_growth_timeline(features)
                }
            except Exception as e:
                predictions[platform] = {
                    'error': str(e),
                    'confidence_score': 0.0
                }
        
        return {
            'predictions': predictions,
            'overall_score': self.calculate_overall_score(predictions),
            'risk_factors': self.identify_risk_factors(features),
            'optimization_priority': self.rank_optimization_opportunities(predictions),
            'release_recommendations': self.generate_release_recommendations(features, predictions)
        }
    
    def extract_features(self, release_data: Dict[str, Any]) -> VideoFeatures:
        """Extract ML features from release data"""
        
        title = release_data.get('title', '')
        description = release_data.get('description', '')
        tags = release_data.get('tags', [])
        genre = release_data.get('genre', 'pop')
        
        return VideoFeatures(
            title_length=len(title),
            title_words=len(title.split()),
            has_numbers=any(char.isdigit() for char in title),
            has_questions='?' in title,
            description_length=len(description),
            tag_count=len(tags),
            thumbnail_score=self.analyze_thumbnail_effectiveness(release_data.get('thumbnail')),
            upload_time_score=self.analyze_upload_timing(release_data.get('upload_time')),
            genre_relevance=self.calculate_genre_relevance(genre),
            trending_keywords_score=self.analyze_trending_keywords(title, tags),
            seasonal_factor=self.get_seasonal_factor(genre, datetime.now()),
            channel_authority=self.estimate_channel_authority(release_data.get('channel_data', {}))
        )
    
    def analyze_thumbnail_effectiveness(self, thumbnail_data: Optional[Dict[str, Any]]) -> float:
        """Analyze thumbnail effectiveness score"""
        if not thumbnail_data:
            return 0.5  # Default neutral score
        
        # Simulated thumbnail analysis (in real implementation, use computer vision)
        base_score = 0.6
        
        # Check for text readability
        if thumbnail_data.get('has_text', False):
            base_score += 0.15
        
        # Check for high contrast
        if thumbnail_data.get('high_contrast', False):
            base_score += 0.1
        
        # Check for face detection
        if thumbnail_data.get('has_faces', False):
            base_score += 0.1
        
        # Check for genre alignment
        if thumbnail_data.get('genre_aligned', False):
            base_score += 0.05
        
        return min(base_score, 1.0)
    
    def analyze_upload_timing(self, upload_time: Optional[str]) -> float:
        """Analyze upload timing effectiveness"""
        if not upload_time:
            return 0.5
        
        try:
            upload_dt = datetime.fromisoformat(upload_time)
            
            # Best days: Thursday-Sunday
            best_days = [3, 4, 5, 6]  # Thu, Fri, Sat, Sun
            day_score = 0.8 if upload_dt.weekday() in best_days else 0.5
            
            # Best hours: 14:00-16:00 and 20:00-22:00
            hour = upload_dt.hour
            time_score = 0.9 if (14 <= hour <= 16 or 20 <= hour <= 22) else 0.6
            
            return (day_score + time_score) / 2
        except:
            return 0.5
    
    def calculate_genre_relevance(self, genre: str) -> float:
        """Calculate genre relevance score"""
        
        # Genre popularity weights (simulated)
        genre_weights = {
            'pop': 0.9,
            'hip-hop': 0.85,
            'electronic': 0.8,
            'rock': 0.75,
            'indie': 0.7,
            'classical': 0.6,
            'jazz': 0.55,
            'folk': 0.5
        }
        
        return genre_weights.get(genre.lower(), 0.6)
    
    def analyze_trending_keywords(self, title: str, tags: List[str]) -> float:
        """Analyze presence of trending keywords"""
        
        # Simulated trending keywords
        trending_keywords = [
            '2025', 'viral', 'trending', 'new', 'latest', 'official', 
            'remix', 'cover', 'reaction', 'challenge', 'shorts'
        ]
        
        all_text = (title + ' ' + ' '.join(tags)).lower()
        trending_count = sum(1 for keyword in trending_keywords if keyword in all_text)
        
        return min(trending_count / 5.0, 1.0)  # Normalize to 0-1
    
    def get_seasonal_factor(self, genre: str, current_date: datetime) -> float:
        """Calculate seasonal relevance factor"""
        
        month = current_date.month
        
        # Seasonal preferences by genre
        seasonal_preferences = {
            'christmas': [11, 12, 1],
            'summer': [6, 7, 8],
            'party': [12, 1, 6, 7],
            'romantic': [2, 6, 12],  # Valentine's, summer, holidays
            'workout': [1, 6, 9]     # New Year, summer, back to school
        }
        
        # Check if genre has seasonal preferences
        for season, months in seasonal_preferences.items():
            if season.lower() in genre.lower() and month in months:
                return 1.2
        
        return 1.0
    
    def estimate_channel_authority(self, channel_data: Dict[str, Any]) -> float:
        """Estimate channel authority score"""
        
        subscribers = channel_data.get('subscribers', 0)
        total_views = channel_data.get('total_views', 0)
        video_count = channel_data.get('video_count', 1)
        
        # Logarithmic scaling for subscribers
        subscriber_score = min(math.log10(max(subscribers, 1)) / 7, 1.0)
        
        # Average views per video
        avg_views_per_video = total_views / video_count
        views_score = min(math.log10(max(avg_views_per_video, 1)) / 6, 1.0)
        
        return (subscriber_score + views_score) / 2
    
    def calculate_overall_score(self, predictions: Dict[str, Any]) -> float:
        """Calculate overall prediction confidence score"""
        
        valid_predictions = [
            pred for pred in predictions.values() 
            if 'confidence_score' in pred and pred['confidence_score'] > 0
        ]
        
        if not valid_predictions:
            return 0.0
        
        # Weighted average by platform importance
        platform_weights = {
            'youtube_views': 0.4,
            'spotify_streams': 0.3,
            'cross_platform_growth': 0.2,
            'viral_potential': 0.1
        }
        
        weighted_score = 0.0
        total_weight = 0.0
        
        for platform, prediction in predictions.items():
            if platform in platform_weights and 'confidence_score' in prediction:
                weight = platform_weights[platform]
                score = prediction['confidence_score']
                weighted_score += weight * score
                total_weight += weight
        
        return weighted_score / total_weight if total_weight > 0 else 0.0
    
    def identify_risk_factors(self, features: VideoFeatures) -> List[str]:
        """Identify potential risk factors for performance"""
        
        risks = []
        
        if features.title_length < 30:
            risks.append("Title too short - may impact SEO")
        elif features.title_length > 60:
            risks.append("Title too long - may get truncated")
        
        if features.description_length < 100:
            risks.append("Description too brief - missing SEO opportunities")
        
        if features.tag_count < 5:
            risks.append("Insufficient tags - limited discoverability")
        
        if features.thumbnail_score < 0.6:
            risks.append("Low thumbnail effectiveness - may impact CTR")
        
        if features.upload_time_score < 0.6:
            risks.append("Suboptimal upload timing - consider better schedule")
        
        if features.channel_authority < 0.3:
            risks.append("Low channel authority - organic reach may be limited")
        
        return risks
    
    def rank_optimization_opportunities(self, predictions: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Rank optimization opportunities by impact potential"""
        
        opportunities = []
        
        for platform, prediction in predictions.items():
            if 'optimization_suggestions' in prediction:
                for suggestion in prediction['optimization_suggestions']:
                    opportunities.append({
                        'platform': platform,
                        'suggestion': suggestion,
                        'confidence': prediction.get('confidence_score', 0),
                        'impact': 'high' if prediction.get('confidence_score', 0) > 0.8 else 'medium'
                    })
        
        # Sort by confidence score
        opportunities.sort(key=lambda x: x['confidence'], reverse=True)
        return opportunities
    
    def generate_release_recommendations(
        self, 
        features: VideoFeatures, 
        predictions: Dict[str, Any]
    ) -> List[str]:
        """Generate strategic release recommendations"""
        
        recommendations = []
        
        # Timing recommendations
        if features.upload_time_score < 0.7:
            recommendations.append("Consider uploading on Thursday-Sunday between 2-4 PM or 8-10 PM")
        
        # Content recommendations
        if features.thumbnail_score < 0.7:
            recommendations.append("Improve thumbnail with high contrast and readable text")
        
        if features.title_length < 40:
            recommendations.append("Expand title to 50-60 characters for better SEO")
        
        # Platform-specific recommendations
        youtube_pred = predictions.get('youtube_views', {})
        if youtube_pred.get('confidence_score', 0) > 0.8:
            recommendations.append("Strong YouTube potential - focus on video SEO optimization")
        
        spotify_pred = predictions.get('spotify_streams', {})
        if spotify_pred.get('confidence_score', 0) > 0.8:
            recommendations.append("High Spotify potential - target playlist curators")
        
        # Viral potential recommendations
        viral_pred = predictions.get('viral_potential', {})
        if viral_pred.get('confidence_score', 0) > 0.7:
            recommendations.append("High viral potential - prepare social media campaign")
        
        return recommendations


class YouTubeViewPredictionModel:
    """Specialized model for YouTube view prediction"""
    
    def __init__(self):
        self.feature_weights = {
            'title_optimization': 0.25,
            'thumbnail_effectiveness': 0.30,
            'upload_timing': 0.15,
            'channel_authority': 0.20,
            'trending_factors': 0.10
        }
    
    async def predict(self, features: VideoFeatures) -> Dict[str, Any]:
        """Predict YouTube performance"""
        
        # Simulate ML model prediction
        base_views = 1000  # Base prediction
        
        # Apply feature multipliers
        title_multiplier = 1 + (features.title_length / 60) * 0.5
        thumbnail_multiplier = 1 + features.thumbnail_score * 2
        timing_multiplier = 1 + features.upload_time_score * 0.8
        authority_multiplier = 1 + features.channel_authority * 3
        trending_multiplier = 1 + features.trending_keywords_score * 1.5
        
        total_multiplier = (
            title_multiplier * thumbnail_multiplier * timing_multiplier * 
            authority_multiplier * trending_multiplier
        )
        
        predicted_views = int(base_views * total_multiplier)
        
        return {
            'predicted_views_24h': predicted_views,
            'predicted_views_7d': predicted_views * 3,
            'predicted_views_30d': predicted_views * 8,
            'ctr_prediction': min(features.thumbnail_score * 10, 8.0),
            'retention_prediction': 45 + (features.title_length / 2),
            'engagement_prediction': features.trending_keywords_score * 5
        }
    
    def get_confidence_score(self, features: VideoFeatures) -> float:
        """Calculate prediction confidence"""
        
        confidence_factors = [
            features.thumbnail_score,
            features.upload_time_score,
            features.channel_authority,
            min(features.title_length / 50, 1.0),
            min(features.description_length / 200, 1.0)
        ]
        
        return sum(confidence_factors) / len(confidence_factors)
    
    def get_optimization_tips(self, features: VideoFeatures) -> List[str]:
        """Generate YouTube-specific optimization tips"""
        
        tips = []
        
        if features.thumbnail_score < 0.7:
            tips.append("Improve thumbnail with bright colors and readable text")
        
        if features.title_length < 40:
            tips.append("Expand title to include more descriptive keywords")
        
        if features.tag_count < 8:
            tips.append("Add more relevant tags for better discoverability")
        
        if features.description_length < 150:
            tips.append("Write detailed description with timestamps and keywords")
        
        return tips
    
    def predict_growth_timeline(self, features: VideoFeatures) -> Dict[str, str]:
        """Predict growth timeline"""
        
        authority_factor = features.channel_authority
        
        if authority_factor > 0.8:
            return {
                'initial_boost': '0-6 hours',
                'peak_performance': '1-3 days',
                'sustained_growth': '1-2 weeks'
            }
        elif authority_factor > 0.5:
            return {
                'initial_boost': '2-12 hours',
                'peak_performance': '3-7 days',
                'sustained_growth': '2-4 weeks'
            }
        else:
            return {
                'initial_boost': '6-24 hours',
                'peak_performance': '1-2 weeks',
                'sustained_growth': '1-2 months'
            }


class SpotifyStreamPredictionModel:
    """Specialized model for Spotify streaming prediction"""
    
    def __init__(self):
        self.genre_multipliers = {
            'pop': 2.0,
            'hip-hop': 1.8,
            'electronic': 1.5,
            'rock': 1.3,
            'indie': 1.1,
            'classical': 0.8
        }
    
    async def predict(self, features: VideoFeatures) -> Dict[str, Any]:
        """Predict Spotify streaming performance"""
        
        base_streams = 500  # Base prediction
        
        # Genre factor
        genre_factor = self.genre_multipliers.get('pop', 1.0)  # Default to pop
        
        # Quality factors
        quality_multiplier = (
            (1 + features.channel_authority * 2) *
            (1 + features.seasonal_factor * 0.5) *
            genre_factor
        )
        
        predicted_streams = int(base_streams * quality_multiplier)
        
        return {
            'predicted_streams_24h': predicted_streams,
            'predicted_streams_7d': predicted_streams * 5,
            'predicted_streams_30d': predicted_streams * 20,
            'playlist_probability': min(features.channel_authority * 100, 80),
            'discover_weekly_chance': features.genre_relevance * 60,
            'viral_coefficient': features.trending_keywords_score * 2
        }
    
    def get_confidence_score(self, features: VideoFeatures) -> float:
        """Calculate Spotify prediction confidence"""
        
        return (features.channel_authority + features.genre_relevance + features.seasonal_factor) / 3
    
    def get_optimization_tips(self, features: VideoFeatures) -> List[str]:
        """Generate Spotify-specific optimization tips"""
        
        tips = []
        
        tips.append("Target genre-specific playlist curators")
        tips.append("Optimize track metadata for Spotify algorithm")
        
        if features.seasonal_factor > 1.1:
            tips.append("Leverage seasonal trends in your marketing")
        
        if features.channel_authority < 0.5:
            tips.append("Build artist profile with regular releases")
        
        return tips
    
    def predict_growth_timeline(self, features: VideoFeatures) -> Dict[str, str]:
        """Predict Spotify growth timeline"""
        
        return {
            'initial_traction': '1-3 days',
            'playlist_consideration': '1-2 weeks',
            'algorithmic_boost': '2-4 weeks'
        }


class CrossPlatformGrowthModel:
    """Model for cross-platform growth prediction"""
    
    async def predict(self, features: VideoFeatures) -> Dict[str, Any]:
        """Predict cross-platform growth potential"""
        
        # Simulate cross-platform synergy calculation
        synergy_score = (
            features.trending_keywords_score * 0.4 +
            features.thumbnail_score * 0.3 +
            features.channel_authority * 0.3
        )
        
        return {
            'cross_platform_multiplier': 1 + synergy_score,
            'social_media_potential': synergy_score * 80,
            'organic_reach_factor': 1 + (synergy_score * 0.5),
            'content_adaptability': features.trending_keywords_score * 90
        }
    
    def get_confidence_score(self, features: VideoFeatures) -> float:
        """Calculate cross-platform prediction confidence"""
        
        return (features.trending_keywords_score + features.thumbnail_score) / 2
    
    def get_optimization_tips(self, features: VideoFeatures) -> List[str]:
        """Generate cross-platform optimization tips"""
        
        return [
            "Create platform-specific content adaptations",
            "Maintain consistent branding across platforms",
            "Leverage trending hashtags and keywords",
            "Plan coordinated release schedule"
        ]
    
    def predict_growth_timeline(self, features: VideoFeatures) -> Dict[str, str]:
        """Predict cross-platform growth timeline"""
        
        return {
            'initial_spread': '1-2 days',
            'cross_pollination': '3-7 days',
            'sustained_growth': '1-4 weeks'
        }


class ViralPotentialModel:
    """Model for viral potential prediction"""
    
    async def predict(self, features: VideoFeatures) -> Dict[str, Any]:
        """Predict viral potential"""
        
        # Viral factors calculation
        viral_factors = {
            'trending_alignment': features.trending_keywords_score,
            'thumbnail_appeal': features.thumbnail_score,
            'title_hook': 1.0 if features.has_questions or features.has_numbers else 0.5,
            'timing_factor': features.upload_time_score,
            'seasonal_boost': features.seasonal_factor
        }
        
        viral_score = sum(viral_factors.values()) / len(viral_factors)
        
        return {
            'viral_probability': min(viral_score * 100, 95),
            'expected_multiplier': 1 + (viral_score * 10),
            'peak_velocity': f"{1 + viral_score * 5:.1f}x normal growth",
            'sustainability': 'high' if viral_score > 0.8 else 'medium' if viral_score > 0.6 else 'low'
        }
    
    def get_confidence_score(self, features: VideoFeatures) -> float:
        """Calculate viral prediction confidence"""
        
        # Viral predictions are inherently less confident
        base_confidence = (
            features.trending_keywords_score * 0.5 +
            features.thumbnail_score * 0.3 +
            features.upload_time_score * 0.2
        )
        
        return min(base_confidence * 0.8, 0.85)  # Cap viral confidence at 85%
    
    def get_optimization_tips(self, features: VideoFeatures) -> List[str]:
        """Generate viral optimization tips"""
        
        tips = []
        
        tips.append("Include trending keywords and hashtags")
        tips.append("Create shareable moments in content")
        
        if features.has_questions:
            tips.append("Question-based titles perform well for engagement")
        
        if features.thumbnail_score > 0.8:
            tips.append("Strong thumbnail - prepare for potential viral scaling")
        
        return tips
    
    def predict_growth_timeline(self, features: VideoFeatures) -> Dict[str, str]:
        """Predict viral growth timeline"""
        
        if features.trending_keywords_score > 0.8:
            return {
                'ignition': '2-6 hours',
                'exponential_phase': '6-48 hours',
                'peak_virality': '1-3 days',
                'decline_phase': '3-7 days'
            }
        else:
            return {
                'ignition': '12-24 hours',
                'exponential_phase': '1-3 days',
                'peak_virality': '3-7 days',
                'decline_phase': '1-2 weeks'
            }


# Create service instance
music_prediction_service = MusicPerformancePrediction()