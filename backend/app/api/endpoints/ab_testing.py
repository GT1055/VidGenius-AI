"""
VidGenius AI - A/B Testing API Endpoints
Advanced A/B testing with smart traffic allocation
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from enum import Enum
from datetime import datetime
import uuid

from app.services.ab_testing_engine import (
    ab_testing_engine,
    ABTestConfiguration,
    TestVariant, 
    TestType,
    PerformanceMetrics
)

router = APIRouter()

class TestTypeEnum(str, Enum):
    title = "title"
    thumbnail = "thumbnail"
    description = "description"
    tags = "tags"
    multi_element = "multi_element"

class TrafficStrategyEnum(str, Enum):
    equal = "equal"
    performance_based = "performance_based"
    smart = "smart"

class TestVariantRequest(BaseModel):
    name: str
    content: Dict[str, Any]

class CreateABTestRequest(BaseModel):
    name: str
    test_type: TestTypeEnum
    variants: List[TestVariantRequest]
    target_platforms: List[str] = ["youtube"]
    success_metrics: List[str] = ["ctr"]
    min_sample_size: int = 100
    confidence_level: float = 0.95
    max_duration_hours: int = 168
    traffic_split_strategy: TrafficStrategyEnum = "smart"

class RecordMetricsRequest(BaseModel):
    variant_id: str
    platform: str = "youtube"
    impressions: int = 0
    clicks: int = 0
    views: int = 0
    engagement_rate: float = 0.0
    ctr: float = 0.0
    retention_rate: float = 0.0
    conversion_rate: float = 0.0

@router.get("/status")
async def ab_testing_service_status():
    """Check A/B testing service status"""
    return {
        "status": "A/B Testing service ready",
        "version": "1.0.0",
        "features": [
            "multi_element_testing",
            "smart_traffic_allocation", 
            "statistical_analysis",
            "performance_optimization",
            "real_time_monitoring"
        ],
        "supported_test_types": [
            "title",
            "thumbnail", 
            "description",
            "tags",
            "multi_element"
        ],
        "traffic_strategies": [
            "equal",
            "performance_based", 
            "smart"
        ]
    }

@router.post("/create-test")
async def create_ab_test(request: CreateABTestRequest):
    """Create new A/B test with intelligent configuration"""
    
    try:
        # Generate test ID
        test_id = f"test_{uuid.uuid4().hex[:8]}"
        
        # Create test variants
        variants = []
        for i, variant_req in enumerate(request.variants):
            variant = TestVariant(
                id=f"variant_{i+1}",
                name=variant_req.name,
                type=TestType(request.test_type.value),
                content=variant_req.content
            )
            variants.append(variant)
        
        # Create test configuration
        config = ABTestConfiguration(
            test_id=test_id,
            name=request.name,
            test_type=TestType(request.test_type.value),
            variants=variants,
            target_platforms=request.target_platforms,
            success_metrics=request.success_metrics,
            min_sample_size=request.min_sample_size,
            confidence_level=request.confidence_level,
            max_duration_hours=request.max_duration_hours,
            traffic_split_strategy=request.traffic_split_strategy.value
        )
        
        # Create the test
        result = await ab_testing_engine.create_ab_test(config)
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        return {
            "success": True,
            "test_created": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"A/B test creation error: {str(e)}")

@router.post("/start-test/{test_id}")
async def start_ab_test(test_id: str):
    """Start A/B test"""
    
    try:
        result = await ab_testing_engine.start_ab_test(test_id)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return {
            "success": True,
            "test_started": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start A/B test: {str(e)}")

@router.post("/record-metrics/{test_id}")
async def record_performance_metrics(test_id: str, request: RecordMetricsRequest):
    """Record performance metrics for A/B test variant"""
    
    try:
        # Create performance metrics object
        metrics = PerformanceMetrics(
            variant_id=request.variant_id,
            platform=request.platform,
            impressions=request.impressions,
            clicks=request.clicks,
            views=request.views,
            engagement_rate=request.engagement_rate,
            ctr=request.ctr,
            retention_rate=request.retention_rate,
            conversion_rate=request.conversion_rate,
            timestamp=datetime.now()
        )
        
        result = await ab_testing_engine.record_performance_data(test_id, request.variant_id, metrics)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return {
            "success": True,
            "metrics_recorded": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to record metrics: {str(e)}")

@router.get("/test-results/{test_id}")
async def get_test_results(test_id: str):
    """Get comprehensive A/B test results and analysis"""
    
    try:
        results = await ab_testing_engine.get_test_results(test_id)
        
        if "error" in results:
            raise HTTPException(status_code=404, detail=results["error"])
        
        return {
            "success": True,
            "test_results": results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get test results: {str(e)}")

@router.post("/stop-test/{test_id}")
async def stop_ab_test(test_id: str, reason: str = "completed"):
    """Stop A/B test and finalize results"""
    
    try:
        result = await ab_testing_engine.stop_ab_test(test_id, reason)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return {
            "success": True,
            "test_stopped": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to stop A/B test: {str(e)}")

@router.get("/running-tests")
async def get_running_tests():
    """Get all currently running A/B tests"""
    
    try:
        result = await ab_testing_engine.get_running_tests()
        
        return {
            "success": True,
            "running_tests": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get running tests: {str(e)}")

@router.get("/test-templates")
async def get_ab_test_templates():
    """Get pre-built A/B test templates for different content types"""
    
    templates = {
        "youtube_title_optimization": {
            "name": "YouTube Title Optimization",
            "test_type": "title",
            "description": "Test different title variations for maximum CTR",
            "suggested_variants": [
                {
                    "name": "Original",
                    "content": {"title": "How to [Original Topic]"}
                },
                {
                    "name": "Question Format", 
                    "content": {"title": "Why Does [Topic] Work So Well?"}
                },
                {
                    "name": "Number Format",
                    "content": {"title": "5 Ways to Master [Topic]"}
                },
                {
                    "name": "Emotional Hook",
                    "content": {"title": "The [Topic] Secret Everyone Ignores"}
                }
            ],
            "success_metrics": ["ctr", "views", "retention_rate"],
            "recommended_duration": "72 hours",
            "min_sample_size": 200
        },
        
        "thumbnail_comparison": {
            "name": "Thumbnail A/B Test",
            "test_type": "thumbnail", 
            "description": "Compare thumbnail designs for optimal click-through rates",
            "suggested_variants": [
                {
                    "name": "High Contrast",
                    "content": {"style": "high_contrast", "text_overlay": True}
                },
                {
                    "name": "Minimalist",
                    "content": {"style": "minimalist", "text_overlay": False}
                },
                {
                    "name": "Face Focus",
                    "content": {"style": "face_focus", "text_overlay": True}
                }
            ],
            "success_metrics": ["ctr", "impressions"],
            "recommended_duration": "48 hours",
            "min_sample_size": 300
        },
        
        "description_optimization": {
            "name": "Description Optimization",
            "test_type": "description",
            "description": "Test different description formats for engagement",
            "suggested_variants": [
                {
                    "name": "Story Format",
                    "content": {"structure": "story", "length": "medium"}
                },
                {
                    "name": "Bullet Points",
                    "content": {"structure": "bullets", "length": "short"}
                },
                {
                    "name": "FAQ Style",
                    "content": {"structure": "faq", "length": "long"}
                }
            ],
            "success_metrics": ["engagement_rate", "retention_rate"],
            "recommended_duration": "96 hours",
            "min_sample_size": 150
        },
        
        "multi_element_test": {
            "name": "Multi-Element Optimization",
            "test_type": "multi_element",
            "description": "Test combinations of title, thumbnail, and description",
            "suggested_variants": [
                {
                    "name": "High Energy",
                    "content": {
                        "title": "[Exciting Title with Numbers]",
                        "thumbnail": "high_contrast_with_text",
                        "description": "short_punchy_format"
                    }
                },
                {
                    "name": "Professional",
                    "content": {
                        "title": "[Professional How-to Title]", 
                        "thumbnail": "clean_minimalist",
                        "description": "detailed_structured_format"
                    }
                }
            ],
            "success_metrics": ["ctr", "engagement_rate", "retention_rate"],
            "recommended_duration": "168 hours",
            "min_sample_size": 500
        }
    }
    
    return {
        "success": True,
        "templates": templates,
        "usage_tips": [
            "Start with single-element tests before multi-element testing",
            "Ensure sufficient sample size for reliable results",
            "Monitor statistical significance before making decisions", 
            "Use smart traffic allocation for optimal performance",
            "Test one hypothesis at a time for clear insights"
        ]
    }

@router.get("/optimization-insights")
async def get_ab_testing_insights():
    """Get insights and best practices for A/B testing"""
    
    insights = {
        "statistical_guidelines": {
            "minimum_confidence": "95% for business decisions",
            "minimum_sample_size": "100+ per variant",
            "test_duration": "At least 1 business cycle",
            "effect_size": "5%+ difference worth testing"
        },
        
        "optimization_strategies": {
            "traffic_allocation": {
                "equal": "Use for initial exploration phase",
                "performance_based": "Shift traffic to better performers", 
                "smart": "AI-powered Thompson Sampling optimization"
            },
            
            "test_sequencing": {
                "start_simple": "Single element tests first",
                "build_complexity": "Multi-element after learning basics",
                "iterate_winners": "Test variations of winning elements"
            }
        },
        
        "common_mistakes": [
            "Stopping tests too early (insufficient data)",
            "Testing too many elements simultaneously", 
            "Ignoring statistical significance",
            "Not accounting for external factors",
            "Over-optimizing for short-term metrics"
        ],
        
        "success_metrics_guide": {
            "ctr": "Primary for thumbnail/title tests", 
            "engagement_rate": "Key for content quality",
            "retention_rate": "Crucial for long-term success",
            "conversion_rate": "Ultimate business metric"
        }
    }
    
    return {
        "success": True,
        "insights": insights,
        "recommended_reading": [
            "Statistical significance in A/B testing",
            "Multi-armed bandit algorithms", 
            "Thompson Sampling for optimization"
        ]
    }

@router.post("/quick-test")
async def create_quick_ab_test(
    test_name: str,
    variant_a: Dict[str, Any],
    variant_b: Dict[str, Any], 
    test_type: TestTypeEnum = TestTypeEnum.title,
    duration_hours: int = 72
):
    """Create a quick 2-variant A/B test"""
    
    try:
        # Create quick test request
        request = CreateABTestRequest(
            name=test_name,
            test_type=test_type,
            variants=[
                TestVariantRequest(name="Variant A", content=variant_a),
                TestVariantRequest(name="Variant B", content=variant_b)
            ],
            max_duration_hours=duration_hours,
            traffic_split_strategy=TrafficStrategyEnum.smart
        )
        
        # Use the main create endpoint
        return await create_ab_test(request)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Quick test creation error: {str(e)}")