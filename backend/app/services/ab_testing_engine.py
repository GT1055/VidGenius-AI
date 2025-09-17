"""
VidGenius AI - Advanced A/B Testing Engine
Dynamic multi-element A/B testing with smart traffic allocation
"""

import asyncio
import json
import math
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum
import uuid
import numpy as np
from scipy import stats

class TestType(Enum):
    """A/B test types"""
    TITLE = "title"
    THUMBNAIL = "thumbnail"
    DESCRIPTION = "description"
    TAGS = "tags"
    MULTI_ELEMENT = "multi_element"

class TestStatus(Enum):
    """Test status"""
    DRAFT = "draft"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class TestVariant:
    """A/B test variant"""
    id: str
    name: str
    type: TestType
    content: Dict[str, Any]
    traffic_allocation: float = 0.0
    performance_metrics: Dict[str, float] = None
    
    def __post_init__(self):
        if self.performance_metrics is None:
            self.performance_metrics = {}

@dataclass
class ABTestConfiguration:
    """A/B test configuration"""
    test_id: str
    name: str
    test_type: TestType
    variants: List[TestVariant]
    target_platforms: List[str]
    success_metrics: List[str]
    min_sample_size: int = 100
    confidence_level: float = 0.95
    max_duration_hours: int = 168  # 7 days
    traffic_split_strategy: str = "equal"  # equal, performance_based, smart
    
@dataclass
class PerformanceMetrics:
    """Performance metrics for A/B test"""
    variant_id: str
    platform: str
    impressions: int = 0
    clicks: int = 0
    views: int = 0
    engagement_rate: float = 0.0
    ctr: float = 0.0
    retention_rate: float = 0.0
    conversion_rate: float = 0.0
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

@dataclass
class ABTestResults:
    """A/B test results"""
    test_id: str
    winner_variant_id: Optional[str]
    statistical_significance: float
    confidence_level: float
    performance_lift: float
    test_duration_hours: int
    total_samples: int
    detailed_results: Dict[str, Dict[str, Any]]
    recommendations: List[str]
    
class SmartTrafficAllocator:
    """Smart traffic allocation for A/B testing"""
    
    def __init__(self):
        self.min_allocation = 0.1  # Minimum 10% traffic per variant
        self.exploration_period = 24  # Hours to collect initial data
        
    def get_initial_allocation(self, variants: List[TestVariant]) -> Dict[str, float]:
        """Equal initial traffic allocation"""
        equal_split = 1.0 / len(variants)
        return {variant.id: equal_split for variant in variants}
    
    def calculate_smart_allocation(
        self,
        variants: List[TestVariant], 
        performance_data: Dict[str, PerformanceMetrics],
        test_duration_hours: int
    ) -> Dict[str, float]:
        """Calculate smart traffic allocation based on performance"""
        
        if test_duration_hours < self.exploration_period:
            # Still in exploration phase, use equal allocation
            return self.get_initial_allocation(variants)
        
        # Calculate performance scores
        scores = {}
        for variant in variants:
            metrics = performance_data.get(variant.id)
            if metrics:
                # Composite performance score
                score = (
                    metrics.ctr * 0.4 +
                    metrics.engagement_rate * 0.3 +
                    metrics.retention_rate * 0.2 +
                    metrics.conversion_rate * 0.1
                )
                scores[variant.id] = max(score, 0.01)  # Minimum score
            else:
                scores[variant.id] = 0.01
        
        # Apply Thompson Sampling for exploitation-exploration balance
        allocations = self._thompson_sampling_allocation(scores)
        
        # Ensure minimum allocation
        for variant_id in allocations:
            allocations[variant_id] = max(allocations[variant_id], self.min_allocation)
        
        # Normalize to sum to 1.0
        total = sum(allocations.values())
        return {vid: alloc/total for vid, alloc in allocations.items()}
    
    def _thompson_sampling_allocation(self, scores: Dict[str, float]) -> Dict[str, float]:
        """Thompson sampling for optimal traffic allocation"""
        
        # Convert scores to beta distribution parameters
        alpha_params = {}
        beta_params = {}
        
        for variant_id, score in scores.items():
            # Convert score to beta distribution parameters
            alpha_params[variant_id] = max(score * 100, 1.0)
            beta_params[variant_id] = max((1 - score) * 100, 1.0)
        
        # Sample from beta distributions
        samples = {}
        for variant_id in scores:
            samples[variant_id] = np.random.beta(
                alpha_params[variant_id], 
                beta_params[variant_id]
            )
        
        # Convert samples to allocation proportions
        total_sample = sum(samples.values())
        allocations = {vid: sample/total_sample for vid, sample in samples.items()}
        
        return allocations

class StatisticalAnalyzer:
    """Statistical analysis for A/B tests"""
    
    def __init__(self):
        self.min_sample_size = 30
        self.default_confidence = 0.95
    
    def calculate_significance(
        self,
        control_metrics: PerformanceMetrics,
        variant_metrics: PerformanceMetrics,
        metric_name: str = "ctr"
    ) -> Tuple[float, float, bool]:
        """Calculate statistical significance between variants"""
        
        control_value = getattr(control_metrics, metric_name, 0)
        variant_value = getattr(variant_metrics, metric_name, 0)
        
        if control_metrics.impressions < self.min_sample_size or variant_metrics.impressions < self.min_sample_size:
            return 0.0, 0.0, False
        
        # Two-proportion z-test
        n1, n2 = control_metrics.impressions, variant_metrics.impressions
        p1, p2 = control_value, variant_value
        
        # Pooled proportion
        pooled_p = (p1 * n1 + p2 * n2) / (n1 + n2)
        
        # Standard error
        se = math.sqrt(pooled_p * (1 - pooled_p) * (1/n1 + 1/n2))
        
        if se == 0:
            return 0.0, 0.0, False
        
        # Z-score
        z_score = (p2 - p1) / se
        
        # P-value (two-tailed)
        p_value = 2 * (1 - stats.norm.cdf(abs(z_score)))
        
        # Statistical significance
        is_significant = p_value < (1 - self.default_confidence)
        
        # Performance lift
        lift = ((p2 - p1) / p1 * 100) if p1 > 0 else 0
        
        return p_value, lift, is_significant
    
    def determine_winner(
        self,
        variants_performance: Dict[str, PerformanceMetrics],
        primary_metric: str = "ctr"
    ) -> Tuple[Optional[str], float, Dict[str, Any]]:
        """Determine winning variant with statistical confidence"""
        
        if len(variants_performance) < 2:
            return None, 0.0, {}
        
        # Find best performing variant
        best_variant = None
        best_score = 0
        
        for variant_id, metrics in variants_performance.items():
            score = getattr(metrics, primary_metric, 0)
            if score > best_score:
                best_score = score
                best_variant = variant_id
        
        if not best_variant:
            return None, 0.0, {}
        
        # Check statistical significance against other variants
        significance_results = {}
        is_statistically_significant = True
        min_p_value = 1.0
        
        best_metrics = variants_performance[best_variant]
        
        for variant_id, metrics in variants_performance.items():
            if variant_id != best_variant:
                p_value, lift, is_sig = self.calculate_significance(
                    metrics, best_metrics, primary_metric
                )
                significance_results[variant_id] = {
                    'p_value': p_value,
                    'lift': lift,
                    'significant': is_sig
                }
                
                if not is_sig:
                    is_statistically_significant = False
                min_p_value = min(min_p_value, p_value)
        
        confidence = 1 - min_p_value if is_statistically_significant else 0.0
        
        return (
            best_variant if is_statistically_significant else None,
            confidence,
            significance_results
        )

class ABTestingEngine:
    """Advanced A/B Testing Engine for VidGenius AI"""
    
    def __init__(self):
        self.traffic_allocator = SmartTrafficAllocator()
        self.statistical_analyzer = StatisticalAnalyzer()
        self.active_tests = {}  # In production, this would be a database
        self.test_results = {}  # In production, this would be a database
        
    async def create_ab_test(
        self,
        test_config: ABTestConfiguration
    ) -> Dict[str, Any]:
        """Create new A/B test"""
        
        try:
            # Validate configuration
            if len(test_config.variants) < 2:
                return {"error": "At least 2 variants required for A/B test"}
            
            # Initialize traffic allocation
            initial_allocation = self.traffic_allocator.get_initial_allocation(
                test_config.variants
            )
            
            # Update variant allocations
            for variant in test_config.variants:
                variant.traffic_allocation = initial_allocation[variant.id]
            
            # Store test configuration
            test_data = {
                "config": asdict(test_config),
                "status": TestStatus.DRAFT.value,
                "created_at": datetime.now().isoformat(),
                "start_time": None,
                "performance_data": {},
                "current_allocation": initial_allocation
            }
            
            self.active_tests[test_config.test_id] = test_data
            
            return {
                "success": True,
                "test_id": test_config.test_id,
                "status": "created",
                "variants": len(test_config.variants),
                "initial_traffic_allocation": initial_allocation
            }
            
        except Exception as e:
            return {"error": f"Failed to create A/B test: {str(e)}"}
    
    async def start_ab_test(self, test_id: str) -> Dict[str, Any]:
        """Start A/B test"""
        
        try:
            if test_id not in self.active_tests:
                return {"error": "Test not found"}
            
            test_data = self.active_tests[test_id]
            test_data["status"] = TestStatus.RUNNING.value
            test_data["start_time"] = datetime.now().isoformat()
            
            return {
                "success": True,
                "test_id": test_id,
                "status": "running",
                "start_time": test_data["start_time"]
            }
            
        except Exception as e:
            return {"error": f"Failed to start A/B test: {str(e)}"}
    
    async def record_performance_data(
        self,
        test_id: str,
        variant_id: str,
        metrics: PerformanceMetrics
    ) -> Dict[str, Any]:
        """Record performance data for variant"""
        
        try:
            if test_id not in self.active_tests:
                return {"error": "Test not found"}
            
            test_data = self.active_tests[test_id]
            
            # Initialize performance data if needed
            if variant_id not in test_data["performance_data"]:
                test_data["performance_data"][variant_id] = []
            
            # Store metrics
            test_data["performance_data"][variant_id].append(asdict(metrics))
            
            # Check if we need to update traffic allocation
            await self._update_traffic_allocation(test_id)
            
            return {
                "success": True,
                "recorded": True,
                "current_allocation": test_data.get("current_allocation", {})
            }
            
        except Exception as e:
            return {"error": f"Failed to record performance data: {str(e)}"}
    
    async def _update_traffic_allocation(self, test_id: str):
        """Update traffic allocation based on performance"""
        
        test_data = self.active_tests[test_id]
        config = ABTestConfiguration(**test_data["config"])
        
        if test_data["status"] != TestStatus.RUNNING.value:
            return
        
        # Calculate test duration
        start_time = datetime.fromisoformat(test_data["start_time"])
        duration_hours = (datetime.now() - start_time).total_seconds() / 3600
        
        # Get latest performance metrics for each variant
        latest_metrics = {}
        for variant_id, performance_history in test_data["performance_data"].items():
            if performance_history:
                latest = performance_history[-1]
                latest_metrics[variant_id] = PerformanceMetrics(**latest)
        
        # Update traffic allocation if we have sufficient data
        if len(latest_metrics) >= 2 and config.traffic_split_strategy == "smart":
            new_allocation = self.traffic_allocator.calculate_smart_allocation(
                config.variants,
                latest_metrics,
                duration_hours
            )
            
            # Update allocations
            test_data["current_allocation"] = new_allocation
            for variant in config.variants:
                variant.traffic_allocation = new_allocation.get(variant.id, 0.0)
    
    async def get_test_results(self, test_id: str) -> Dict[str, Any]:
        """Get current test results and analysis"""
        
        try:
            if test_id not in self.active_tests:
                return {"error": "Test not found"}
            
            test_data = self.active_tests[test_id]
            config = ABTestConfiguration(**test_data["config"])
            
            # Get latest performance metrics
            latest_metrics = {}
            for variant_id, performance_history in test_data["performance_data"].items():
                if performance_history:
                    latest = performance_history[-1]
                    latest_metrics[variant_id] = PerformanceMetrics(**latest)
            
            # Statistical analysis
            winner_id, confidence, significance_results = self.statistical_analyzer.determine_winner(
                latest_metrics, config.success_metrics[0] if config.success_metrics else "ctr"
            )
            
            # Calculate performance lift
            performance_lift = 0.0
            if winner_id and len(latest_metrics) >= 2:
                winner_score = getattr(latest_metrics[winner_id], config.success_metrics[0], 0)
                control_scores = [
                    getattr(metrics, config.success_metrics[0], 0)
                    for vid, metrics in latest_metrics.items()
                    if vid != winner_id
                ]
                if control_scores:
                    avg_control = sum(control_scores) / len(control_scores)
                    if avg_control > 0:
                        performance_lift = ((winner_score - avg_control) / avg_control) * 100
            
            # Generate recommendations
            recommendations = await self._generate_test_recommendations(
                test_id, latest_metrics, winner_id, confidence
            )
            
            return {
                "success": True,
                "test_id": test_id,
                "status": test_data["status"],
                "winner_variant_id": winner_id,
                "statistical_confidence": confidence,
                "performance_lift_percent": performance_lift,
                "current_traffic_allocation": test_data.get("current_allocation", {}),
                "variant_performance": {
                    vid: asdict(metrics) for vid, metrics in latest_metrics.items()
                },
                "significance_analysis": significance_results,
                "recommendations": recommendations
            }
            
        except Exception as e:
            return {"error": f"Failed to get test results: {str(e)}"}
    
    async def _generate_test_recommendations(
        self,
        test_id: str,
        metrics: Dict[str, PerformanceMetrics],
        winner_id: Optional[str],
        confidence: float
    ) -> List[str]:
        """Generate actionable recommendations based on test results"""
        
        recommendations = []
        
        if confidence > 0.95:
            recommendations.append(f"✅ Clear winner identified with {confidence:.1%} confidence")
            if winner_id:
                recommendations.append(f"🚀 Implement variant '{winner_id}' for maximum performance")
        elif confidence > 0.8:
            recommendations.append(f"⚠️ Potential winner with {confidence:.1%} confidence - consider running longer")
        else:
            recommendations.append("📊 Continue test - no statistically significant winner yet")
        
        # Sample size recommendations
        total_samples = sum(metrics.impressions for metrics in metrics.values())
        if total_samples < 1000:
            recommendations.append("📈 Increase sample size for more reliable results")
        
        # Performance insights
        if metrics:
            ctr_values = [m.ctr for m in metrics.values()]
            if max(ctr_values) - min(ctr_values) > 0.02:  # 2% difference
                recommendations.append("🎯 Significant CTR variation detected - focus on winning elements")
        
        return recommendations
    
    async def stop_ab_test(self, test_id: str, reason: str = "completed") -> Dict[str, Any]:
        """Stop A/B test and finalize results"""
        
        try:
            if test_id not in self.active_tests:
                return {"error": "Test not found"}
            
            test_data = self.active_tests[test_id]
            test_data["status"] = TestStatus.COMPLETED.value
            test_data["end_time"] = datetime.now().isoformat()
            test_data["stop_reason"] = reason
            
            # Get final results
            results = await self.get_test_results(test_id)
            
            # Move to results storage
            self.test_results[test_id] = test_data
            
            return {
                "success": True,
                "test_id": test_id,
                "status": "completed",
                "final_results": results
            }
            
        except Exception as e:
            return {"error": f"Failed to stop A/B test: {str(e)}"}
    
    async def get_running_tests(self) -> Dict[str, Any]:
        """Get all currently running tests"""
        
        running_tests = []
        for test_id, test_data in self.active_tests.items():
            if test_data["status"] == TestStatus.RUNNING.value:
                config = ABTestConfiguration(**test_data["config"])
                
                # Calculate test duration
                start_time = datetime.fromisoformat(test_data["start_time"])
                duration_hours = (datetime.now() - start_time).total_seconds() / 3600
                
                running_tests.append({
                    "test_id": test_id,
                    "name": config.name,
                    "type": config.test_type.value,
                    "variants_count": len(config.variants),
                    "duration_hours": round(duration_hours, 1),
                    "target_platforms": config.target_platforms,
                    "current_allocation": test_data.get("current_allocation", {})
                })
        
        return {
            "success": True,
            "running_tests_count": len(running_tests),
            "tests": running_tests
        }

# Initialize global A/B testing engine
ab_testing_engine = ABTestingEngine()