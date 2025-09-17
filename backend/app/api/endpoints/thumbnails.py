"""
VidGenius AI - Thumbnail Generation & Analysis API Endpoints  
Advanced AI-powered thumbnail creation, frame extraction, and optimization
"""

from fastapi import APIRouter, HTTPException, Query, UploadFile, File
from typing import List, Dict, Optional
from pydantic import BaseModel
from enum import Enum

from app.services.thumbnail_generator import (
    thumbnail_generator,
    ThumbnailStyle,
    QualityMetric
)

router = APIRouter()

class ThumbnailStyleEnum(str, Enum):
    gaming = "gaming"
    music = "music"
    educational = "educational"
    entertainment = "entertainment"
    business = "business"
    vlog = "vlog"
    tech = "tech"
    cooking = "cooking"

class FrameExtractionRequest(BaseModel):
    video_url: str
    num_frames: int = 3
    analysis_type: str = "auto"  # auto, gaming, music, educational, etc.

class ThumbnailAnalysisRequest(BaseModel):
    thumbnail_url: str
    video_title: str = ""
    video_category: str = "general"

class ThumbnailGenerationRequest(BaseModel):
    base_frame_url: str
    video_title: str
    style: ThumbnailStyleEnum
    custom_text: str = ""
    color_scheme: str = "auto"

class BatchGenerationRequest(BaseModel):
    base_frame_url: str
    video_title: str
    num_variants: int = 5

class ThumbnailComparisonRequest(BaseModel):
    thumbnail_urls: List[str]
    video_title: str = ""
    video_category: str = "general"

@router.get("/status")
async def thumbnail_service_status():
    """Check thumbnail generation service status"""
    return {
        "status": "Thumbnail service ready",
        "version": "2.0.0",
        "features": [
            "ai_frame_extraction",
            "thumbnail_generation",
            "quality_analysis",
            "improvement_suggestions",
            "batch_variants",
            "competitive_analysis",
            "performance_prediction"
        ],
        "supported_styles": [style.value for style in ThumbnailStyle],
        "quality_metrics": [metric.value for metric in QualityMetric]
    }

@router.post("/extract-frames")
async def extract_best_frames(request: FrameExtractionRequest):
    """Extract the best frames from video for thumbnail creation"""
    
    try:
        frames = await thumbnail_generator.extract_best_frames(
            request.video_url,
            request.num_frames,
            request.analysis_type
        )
        
        # Format frame data for response
        frame_data = []
        for frame in frames:
            frame_data.append({
                "timestamp": frame.timestamp,
                "frame_url": f"/temp/frames/{frame.frame_path}",  # In production, would be actual URL
                "quality_score": frame.quality_score,
                "metrics": {
                    "brightness": frame.brightness,
                    "contrast": frame.contrast,
                    "sharpness": frame.sharpness,
                    "face_count": frame.face_count,
                    "emotion_score": frame.emotion_score,
                    "composition_score": frame.composition_score,
                    "color_vibrancy": frame.color_vibrancy,
                    "action_score": frame.action_score
                },
                "recommended_for": await _get_frame_recommendations(frame)
            })
        
        return {
            "success": True,
            "extracted_frames": frame_data,
            "analysis_summary": {
                "content_type": request.analysis_type,
                "best_frame_timestamp": frames[0].timestamp if frames else 0,
                "average_quality": sum(f.quality_score for f in frames) / len(frames) if frames else 0,
                "optimization_tips": await _get_frame_optimization_tips(frames, request.analysis_type)
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Frame extraction error: {str(e)}")

@router.post("/analyze-thumbnail") 
async def analyze_existing_thumbnail(request: ThumbnailAnalysisRequest):
    """Analyze existing thumbnail and provide comprehensive improvement suggestions"""
    
    try:
        analysis = await thumbnail_generator.analyze_existing_thumbnail(
            request.thumbnail_url,
            request.video_title,
            request.video_category
        )
        
        return {
            "success": True,
            "thumbnail_analysis": {
                "overall_score": analysis.overall_score,
                "grade": _get_quality_grade(analysis.overall_score),
                "estimated_ctr": analysis.estimated_ctr,
                "quality_breakdown": analysis.quality_metrics,
                "color_analysis": analysis.color_analysis,
                "composition_analysis": analysis.composition_analysis,
                "text_analysis": analysis.text_analysis,
                "competitive_benchmark": analysis.competitive_analysis,
                "improvement_suggestions": analysis.improvement_suggestions,
                "priority_improvements": _get_priority_improvements(analysis.improvement_suggestions)
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Thumbnail analysis error: {str(e)}")

@router.post("/generate-thumbnail")
async def generate_ai_thumbnail(request: ThumbnailGenerationRequest):
    """Generate AI-optimized thumbnail from base frame"""
    
    try:
        # Mock frame path - in production would download from URL
        base_frame_path = f"/tmp/base_frame_{request.video_title[:10]}.jpg"
        
        generated = await thumbnail_generator.generate_ai_thumbnail(
            base_frame_path,
            request.video_title,
            ThumbnailStyle(request.style.value),
            request.custom_text,
            request.color_scheme
        )
        
        return {
            "success": True,
            "generated_thumbnail": {
                "thumbnail_url": f"/temp/generated/{generated.thumbnail_path}",
                "style_applied": generated.style.value,
                "quality_score": generated.quality_score,
                "performance_prediction": generated.predicted_performance,
                "design_elements": generated.design_elements,
                "color_scheme": generated.color_scheme,
                "text_elements": generated.text_elements,
                "optimization_tips": await _get_generation_tips(generated),
                "download_formats": ["PNG", "JPG", "WebP"]
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Thumbnail generation error: {str(e)}")

@router.post("/generate-variants")
async def generate_thumbnail_variants(request: BatchGenerationRequest):
    """Generate multiple thumbnail variants for A/B testing"""
    
    try:
        # Mock frame path
        base_frame_path = f"/tmp/base_frame_{request.video_title[:10]}.jpg"
        
        variants = await thumbnail_generator.batch_generate_variants(
            base_frame_path,
            request.video_title,
            request.num_variants
        )
        
        variant_data = []
        for i, variant in enumerate(variants):
            variant_data.append({
                "variant_id": f"variant_{i+1}",
                "thumbnail_url": f"/temp/variants/{variant.thumbnail_path}",
                "style": variant.style.value,
                "quality_score": variant.quality_score,
                "predicted_ctr": variant.predicted_performance.get("estimated_ctr", 0),
                "performance_category": variant.predicted_performance.get("performance_category", "medium"),
                "design_elements": variant.design_elements,
                "color_scheme": variant.color_scheme,
                "expected_views_lift": variant.predicted_performance.get("expected_views_lift", "+0%")
            })
        
        return {
            "success": True,
            "thumbnail_variants": variant_data,
            "testing_recommendations": {
                "recommended_test_duration": "7-14 days",
                "minimum_views_per_variant": 1000,
                "success_metrics": ["CTR", "Average View Duration", "Engagement Rate"],
                "best_variant": variant_data[0]["variant_id"] if variant_data else None
            },
            "optimization_summary": {
                "total_variants": len(variants),
                "quality_range": f"{min(v.quality_score for v in variants):.1f} - {max(v.quality_score for v in variants):.1f}",
                "ctr_range": f"{min(float(v.predicted_performance.get('estimated_ctr', 0)) for v in variants):.1f}% - {max(float(v.predicted_performance.get('estimated_ctr', 0)) for v in variants):.1f}%"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch generation error: {str(e)}")

@router.post("/compare-thumbnails")
async def compare_multiple_thumbnails(request: ThumbnailComparisonRequest):
    """Compare multiple thumbnails and provide optimization recommendations"""
    
    try:
        comparison = await thumbnail_generator.compare_thumbnails(
            request.thumbnail_urls,
            request.video_title,
            request.video_category
        )
        
        return {
            "success": True,
            "comparison_results": {
                "best_thumbnail": {
                    "index": comparison["best_thumbnail"]["thumbnail_index"],
                    "url": comparison["best_thumbnail"]["url"],
                    "score": comparison["best_thumbnail"]["analysis"].overall_score,
                    "estimated_ctr": comparison["best_thumbnail"]["analysis"].estimated_ctr,
                    "why_best": _explain_best_thumbnail(comparison["best_thumbnail"]["analysis"])
                },
                "performance_ranking": [
                    {
                        "rank": i + 1,
                        "thumbnail_index": item["thumbnail_index"],
                        "score": item["analysis"].overall_score,
                        "estimated_ctr": item["analysis"].estimated_ctr,
                        "strengths": _identify_strengths(item["analysis"]),
                        "weaknesses": _identify_weaknesses(item["analysis"])
                    }
                    for i, item in enumerate(comparison["performance_ranking"])
                ],
                "key_differences": comparison["key_differences"],
                "optimization_recommendations": comparison["optimization_recommendations"],
                "potential_improvements": comparison["estimated_performance_lift"]
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison error: {str(e)}")

@router.get("/style-guide/{style}")
async def get_style_guide(style: ThumbnailStyleEnum):
    """Get comprehensive style guide for specific thumbnail style"""
    
    style_guides = {
        "gaming": {
            "name": "Gaming Thumbnail Style",
            "description": "High-energy, action-packed thumbnails for gaming content",
            "color_palette": ["#00FF41", "#FF0080", "#FFFF00", "#FF4500"],
            "typography": {
                "primary_font": "Bold, condensed fonts",
                "font_size": "Large (48-72px)",
                "text_effects": ["Drop shadow", "Glow", "Outline"]
            },
            "composition": {
                "focal_points": "Character faces, action moments",
                "rule_of_thirds": "Place key elements at intersection points",
                "background": "High contrast, dynamic backgrounds"
            },
            "best_practices": [
                "Use bright, saturated colors",
                "Include recognizable game characters or elements",
                "Add excitement with action poses",
                "Keep text large and readable",
                "Use contrasting colors for text overlay"
            ],
            "avoid": [
                "Cluttered compositions",
                "Too much text",
                "Dull or muted colors",
                "Small faces or details"
            ],
            "performance_benchmarks": {
                "average_ctr": "8.5%",
                "top_performers_ctr": "12-15%",
                "engagement_rate": "85%"
            }
        },
        "music": {
            "name": "Music Thumbnail Style", 
            "description": "Vibrant, emotional thumbnails for music content",
            "color_palette": ["#9D4EDD", "#F72585", "#4CC9F0", "#FFD23F"],
            "typography": {
                "primary_font": "Creative, stylized fonts",
                "font_size": "Medium-Large (36-60px)",
                "text_effects": ["Gradient", "Metallic", "Neon glow"]
            },
            "composition": {
                "focal_points": "Artist faces, instruments, mood",
                "rule_of_thirds": "Balance artist and text elements",
                "background": "Abstract, mood-setting backgrounds"
            },
            "best_practices": [
                "Show artist emotion and personality",
                "Use colors that match song mood",
                "Include musical instruments or notes",
                "Create visual rhythm with composition",
                "Add slight blur for dreamy effect"
            ],
            "avoid": [
                "Generic stock photos",
                "Overuse of effects",
                "Ignoring brand consistency",
                "Poor lighting on faces"
            ],
            "performance_benchmarks": {
                "average_ctr": "7.2%",
                "top_performers_ctr": "10-13%",
                "engagement_rate": "78%"
            }
        }
        # Add other styles as needed
    }
    
    guide = style_guides.get(style.value, {
        "name": f"{style.value.title()} Style",
        "description": f"Professional thumbnail style for {style.value} content",
        "best_practices": ["Use high contrast", "Clear readable text", "Focus on key elements"],
        "performance_benchmarks": {"average_ctr": "7.0%"}
    })
    
    return {
        "success": True,
        "style_guide": guide,
        "examples": f"/examples/{style.value}/",
        "templates": f"/templates/{style.value}/"
    }

@router.get("/quality-metrics")
async def get_quality_metrics_info():
    """Get detailed information about thumbnail quality metrics"""
    
    metrics_info = {
        "contrast": {
            "name": "Contrast",
            "description": "Difference between light and dark areas",
            "ideal_range": "0.6 - 0.9",
            "weight_in_score": "15%",
            "improvement_tips": [
                "Increase brightness difference between foreground and background",
                "Use complementary colors",
                "Add subtle shadows or highlights"
            ]
        },
        "brightness": {
            "name": "Brightness", 
            "description": "Overall lightness of the image",
            "ideal_range": "0.5 - 0.8",
            "weight_in_score": "10%",
            "improvement_tips": [
                "Avoid too dark or too bright images",
                "Optimize for mobile viewing",
                "Consider thumbnail size display"
            ]
        },
        "color_vibrancy": {
            "name": "Color Vibrancy",
            "description": "Saturation and intensity of colors",
            "ideal_range": "0.6 - 0.9",
            "weight_in_score": "15%", 
            "improvement_tips": [
                "Boost saturation by 20-40%",
                "Use vibrant accent colors",
                "Avoid washed-out colors"
            ]
        },
        "sharpness": {
            "name": "Sharpness",
            "description": "Clarity and definition of details",
            "ideal_range": "0.7 - 1.0",
            "weight_in_score": "10%",
            "improvement_tips": [
                "Use high-resolution source images",
                "Apply unsharp mask filter",
                "Avoid over-compression"
            ]
        },
        "composition": {
            "name": "Composition",
            "description": "Arrangement and balance of visual elements",
            "ideal_range": "0.7 - 1.0",
            "weight_in_score": "15%",
            "improvement_tips": [
                "Follow rule of thirds",
                "Create visual hierarchy",
                "Balance elements across frame"
            ]
        },
        "text_readability": {
            "name": "Text Readability",
            "description": "Clarity and legibility of text elements", 
            "ideal_range": "0.8 - 1.0",
            "weight_in_score": "15%",
            "improvement_tips": [
                "Use high contrast text colors",
                "Add drop shadows or outlines",
                "Choose appropriate font sizes"
            ]
        },
        "face_detection": {
            "name": "Face Detection",
            "description": "Presence and clarity of human faces",
            "ideal_range": "0.5 - 1.0",
            "weight_in_score": "10%",
            "improvement_tips": [
                "Include clear facial expressions",
                "Position faces in upper third",
                "Ensure good lighting on faces"
            ]
        }
    }
    
    return {
        "success": True,
        "quality_metrics": metrics_info,
        "scoring_system": {
            "total_score": "0-100 points",
            "grade_system": {
                "A+": "90-100 (Excellent)",
                "A": "80-89 (Very Good)",
                "B": "70-79 (Good)", 
                "C": "60-69 (Average)",
                "D": "50-59 (Below Average)",
                "F": "0-49 (Poor)"
            }
        },
        "optimization_priority": [
            "Text readability (highest impact)",
            "Color vibrancy (high impact)",
            "Contrast (high impact)",
            "Composition (medium impact)",
            "Sharpness (medium impact)",
            "Brightness (medium impact)",
            "Face detection (context-dependent)"
        ]
    }

@router.get("/trending-elements")
async def get_trending_thumbnail_elements():
    """Get currently trending thumbnail design elements and techniques"""
    
    return {
        "success": True,
        "trending_elements": {
            "2024_trends": [
                {
                    "element": "Minimalist Design",
                    "description": "Clean, uncluttered layouts with focus on key elements",
                    "usage_increase": "+35%",
                    "best_for": ["Educational", "Business", "Tech"]
                },
                {
                    "element": "Bold Typography",
                    "description": "Large, impactful text with strong contrast",
                    "usage_increase": "+28%",
                    "best_for": ["All categories"]
                },
                {
                    "element": "Emotional Expressions",
                    "description": "Strong facial expressions to convey emotion",
                    "usage_increase": "+22%",
                    "best_for": ["Entertainment", "Vlog", "Music"]
                },
                {
                    "element": "Neon Colors",
                    "description": "Bright, electric colors for attention-grabbing effect",
                    "usage_increase": "+31%",
                    "best_for": ["Gaming", "Tech", "Music"]
                },
                {
                    "element": "Arrow Overlays",
                    "description": "Directional elements to guide viewer attention",
                    "usage_increase": "+18%",
                    "best_for": ["Educational", "How-to", "Gaming"]
                }
            ],
            "color_trends": {
                "hot_colors": ["#FF0080", "#00FF41", "#FFD700", "#FF4500"],
                "popular_combinations": [
                    ["#FF0080", "#FFFFFF"],
                    ["#00FF41", "#000000"], 
                    ["#FFD700", "#8B0000"],
                    ["#FF4500", "#1E90FF"]
                ]
            },
            "performance_data": {
                "thumbnails_with_faces": "+23% CTR vs without",
                "bright_colors": "+18% engagement vs muted",
                "large_text": "+15% readability score",
                "high_contrast": "+20% mobile performance"
            }
        }
    }

# Helper functions

async def _get_frame_recommendations(frame) -> List[str]:
    """Get recommendations for specific frame"""
    recommendations = []
    
    if frame.face_count > 0:
        recommendations.append("Good for personal/vlog content")
    if frame.action_score > 0.7:
        recommendations.append("Perfect for gaming/sports content") 
    if frame.emotion_score > 0.8:
        recommendations.append("Excellent emotional appeal")
    if frame.composition_score > 0.8:
        recommendations.append("Strong composition")
        
    return recommendations or ["General purpose thumbnail"]

async def _get_frame_optimization_tips(frames, content_type: str) -> List[str]:
    """Get optimization tips based on extracted frames"""
    tips = []
    
    if not frames:
        return ["No frames extracted - check video format and accessibility"]
    
    avg_brightness = sum(f.brightness for f in frames) / len(frames)
    avg_contrast = sum(f.contrast for f in frames) / len(frames)
    
    if avg_brightness < 0.5:
        tips.append("Consider brightening frames for better visibility")
    if avg_contrast < 0.6:
        tips.append("Increase contrast between elements")
        
    total_faces = sum(f.face_count for f in frames)
    if total_faces == 0 and content_type in ["vlog", "educational"]:
        tips.append("Consider including human faces for better connection")
        
    return tips or ["Frames look good - ready for thumbnail generation"]

def _get_quality_grade(score: float) -> str:
    """Convert quality score to letter grade"""
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

def _get_priority_improvements(suggestions: List[Dict]) -> List[Dict]:
    """Get top priority improvements"""
    high_priority = [s for s in suggestions if s.get("priority") == "high"]
    return high_priority[:3]  # Top 3 high priority items

async def _get_generation_tips(generated) -> List[str]:
    """Get tips for generated thumbnail"""
    tips = []
    
    if generated.quality_score >= 90:
        tips.append("Excellent quality - ready to use!")
    elif generated.quality_score >= 80:
        tips.append("High quality - minor tweaks may improve performance")
    else:
        tips.append("Consider regenerating with different style or colors")
        
    ctr = generated.predicted_performance.get("estimated_ctr", 0)
    if ctr < 6:
        tips.append("Try brighter colors or larger text for better CTR")
    elif ctr > 9:
        tips.append("Great predicted performance - test against current thumbnail")
        
    return tips

def _explain_best_thumbnail(analysis) -> List[str]:
    """Explain why a thumbnail is ranked best"""
    reasons = []
    
    if analysis.overall_score > 85:
        reasons.append("Highest overall quality score")
    if analysis.estimated_ctr > 8:
        reasons.append("Strong predicted click-through rate")
        
    # Check specific strengths
    if analysis.quality_metrics.get("contrast", 0) > 0.8:
        reasons.append("Excellent contrast")
    if analysis.quality_metrics.get("color_vibrancy", 0) > 0.8:
        reasons.append("Vibrant, eye-catching colors")
    if analysis.quality_metrics.get("text_readability", 0) > 0.8:
        reasons.append("Highly readable text")
        
    return reasons or ["Best overall balance of quality factors"]

def _identify_strengths(analysis) -> List[str]:
    """Identify strengths of a thumbnail"""
    strengths = []
    metrics = analysis.quality_metrics
    
    if metrics.get("contrast", 0) > 0.7:
        strengths.append("Good contrast")
    if metrics.get("color_vibrancy", 0) > 0.7:
        strengths.append("Vibrant colors") 
    if metrics.get("text_readability", 0) > 0.7:
        strengths.append("Readable text")
    if metrics.get("composition", 0) > 0.7:
        strengths.append("Well composed")
        
    return strengths or ["Basic quality maintained"]

def _identify_weaknesses(analysis) -> List[str]:
    """Identify weaknesses of a thumbnail"""
    weaknesses = []
    metrics = analysis.quality_metrics
    
    if metrics.get("contrast", 1) < 0.5:
        weaknesses.append("Low contrast")
    if metrics.get("color_vibrancy", 1) < 0.5:
        weaknesses.append("Dull colors")
    if metrics.get("text_readability", 1) < 0.6:
        weaknesses.append("Poor text readability")
    if metrics.get("brightness", 0.5) < 0.3 or metrics.get("brightness", 0.5) > 0.9:
        weaknesses.append("Brightness issues")
        
    return weaknesses or ["Minor optimization opportunities"]