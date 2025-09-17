'use client';

import { useState, useEffect } from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { Progress } from './ui/progress';
import { Switch } from './ui/switch';

interface PerformanceOptimizerProps {
  isOpen: boolean;
  onClose: () => void;
}

interface OptimizationSuggestion {
  type: string;
  priority: 'critical' | 'high' | 'medium' | 'low';
  title: string;
  description: string;
  expectedImpact: string;
  implementationEffort: string;
  timeline: string;
  confidenceScore: number;
  videoId?: string;
}

interface PerformanceMetric {
  name: string;
  current: number;
  target: number;
  trend: 'up' | 'down' | 'stable';
  change: string;
  status: 'good' | 'warning' | 'critical';
}

interface TriggerConfig {
  id: string;
  name: string;
  description: string;
  enabled: boolean;
  threshold: number;
  frequency: string;
}

const sampleSuggestions: OptimizationSuggestion[] = [
  {
    type: 'thumbnail',
    priority: 'critical',
    title: 'Update thumbnail for "Nursery Rhymes Collection"',
    description: 'Current thumbnail has low click-through rate. AI suggests brighter colors and larger text.',
    expectedImpact: '+23% CTR increase',
    implementationEffort: 'Low (5 minutes)',
    timeline: 'Immediate',
    confidenceScore: 0.87,
    videoId: '1'
  },
  {
    type: 'title',
    priority: 'high',
    title: 'Optimize title structure for better SEO',
    description: 'Add trending keywords and improve emotional triggers in titles.',
    expectedImpact: '+15% organic reach',
    implementationEffort: 'Medium (15 minutes)',
    timeline: '1-2 hours',
    confidenceScore: 0.73
  },
  {
    type: 'timing',
    priority: 'high',
    title: 'Adjust publishing schedule',
    description: 'Your audience is most active 2 hours earlier than current posting time.',
    expectedImpact: '+18% initial engagement',
    implementationEffort: 'Low (1 minute)',
    timeline: 'Next video',
    confidenceScore: 0.91
  },
  {
    type: 'tags',
    priority: 'medium',
    title: 'Add trending regional tags',
    description: 'Include location-specific tags for better local discovery.',
    expectedImpact: '+8% discovery rate',
    implementationEffort: 'Low (3 minutes)',
    timeline: 'Immediate',
    confidenceScore: 0.65
  }
];

const performanceMetrics: PerformanceMetric[] = [
  {
    name: 'Click-Through Rate',
    current: 8.3,
    target: 10.0,
    trend: 'up',
    change: '+1.2%',
    status: 'good'
  },
  {
    name: 'Average Watch Time',
    current: 4.2,
    target: 5.0,
    trend: 'up',
    change: '+0.3 min',
    status: 'warning'
  },
  {
    name: 'Retention Rate',
    current: 68.5,
    target: 75.0,
    trend: 'stable',
    change: '+0.1%',
    status: 'warning'
  },
  {
    name: 'Engagement Rate',
    current: 5.8,
    target: 6.5,
    change: '+0.5%',
    trend: 'up',
    status: 'good'
  }
];

const triggerConfigs: TriggerConfig[] = [
  {
    id: 'low_ctr',
    name: 'Low Click-Through Rate',
    description: 'Automatically suggests thumbnail and title optimizations',
    enabled: true,
    threshold: 5.0,
    frequency: 'Real-time'
  },
  {
    id: 'drop_retention',
    name: 'Retention Drop Detection',
    description: 'Monitors retention patterns and suggests content improvements',
    enabled: true,
    threshold: 60.0,
    frequency: 'Every hour'
  },
  {
    id: 'trending_keywords',
    name: 'Trending Keywords Alert',
    description: 'Identifies new trending keywords in your niche',
    enabled: true,
    threshold: 0.8,
    frequency: 'Daily'
  },
  {
    id: 'competitor_analysis',
    name: 'Competitor Performance',
    description: 'Tracks competitor strategies and suggests adaptations',
    enabled: false,
    threshold: 0.7,
    frequency: 'Weekly'
  },
  {
    id: 'audience_behavior',
    name: 'Audience Behavior Changes',
    description: 'Detects shifts in audience preferences and viewing patterns',
    enabled: true,
    threshold: 0.75,
    frequency: 'Daily'
  }
];

export default function PerformanceOptimizer({ isOpen, onClose }: PerformanceOptimizerProps) {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [suggestions, setSuggestions] = useState<OptimizationSuggestion[]>(sampleSuggestions);
  const [triggers, setTriggers] = useState<TriggerConfig[]>(triggerConfigs);
  const [autoOptimizationEnabled, setAutoOptimizationEnabled] = useState(true);

  if (!isOpen) return null;

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'critical': return 'text-red-600 bg-red-100';
      case 'high': return 'text-orange-600 bg-orange-100';
      case 'medium': return 'text-yellow-600 bg-yellow-100';
      case 'low': return 'text-blue-600 bg-blue-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'good': return 'text-green-600';
      case 'warning': return 'text-yellow-600';
      case 'critical': return 'text-red-600';
      default: return 'text-gray-600';
    }
  };

  const getTrendIcon = (trend: string) => {
    switch (trend) {
      case 'up': return '📈';
      case 'down': return '📉';
      case 'stable': return '➡️';
      default: return '📊';
    }
  };

  const handleImplementSuggestion = async (suggestionId: number) => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/performance/implement-suggestion`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ suggestion_id: suggestionId })
      });

      if (response.ok) {
        setSuggestions(prev => prev.filter((_, index) => index !== suggestionId));
      }
    } catch (error) {
      console.error('Error implementing suggestion:', error);
    }
  };

  const handleToggleTrigger = (triggerId: string) => {
    setTriggers(prev => 
      prev.map(trigger => 
        trigger.id === triggerId 
          ? { ...trigger, enabled: !trigger.enabled }
          : trigger
      )
    );
  };

  const handleRunOptimization = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/performance/run-optimization`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ channel_id: 'demo_channel' })
      });

      if (response.ok) {
        const result = await response.json();
        console.log('Optimization completed:', result);
      }
    } catch (error) {
      console.error('Error running optimization:', error);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-7xl w-full max-h-[90vh] overflow-hidden">
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Performance Optimizer</h2>
            <p className="text-gray-600">AI-powered auto-dynamic optimization with real-time triggers</p>
          </div>
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <span className="text-sm text-gray-700">Auto-Optimization</span>
              <Switch 
                checked={autoOptimizationEnabled}
                onCheckedChange={setAutoOptimizationEnabled}
              />
            </div>
            <Button variant="outline" onClick={onClose}>✕</Button>
          </div>
        </div>

        <div className="p-6 overflow-y-auto max-h-[calc(90vh-100px)]">
          <Tabs value={activeTab} onValueChange={setActiveTab}>
            <TabsList className="grid w-full grid-cols-4">
              <TabsTrigger value="dashboard">Performance Dashboard</TabsTrigger>
              <TabsTrigger value="suggestions">AI Suggestions</TabsTrigger>
              <TabsTrigger value="triggers">Auto-Triggers</TabsTrigger>
              <TabsTrigger value="analytics">Deep Analytics</TabsTrigger>
            </TabsList>

            <TabsContent value="dashboard" className="space-y-6">
              {/* Performance Metrics Overview */}
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {performanceMetrics.map((metric, index) => (
                  <Card key={index}>
                    <CardHeader className="pb-2">
                      <CardTitle className="text-sm font-medium text-gray-600">
                        {metric.name}
                      </CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="flex items-center justify-between mb-2">
                        <div className="text-2xl font-bold">
                          {metric.current}
                          {metric.name.includes('Rate') ? '%' : metric.name.includes('Time') ? 'm' : ''}
                        </div>
                        <div className="flex items-center space-x-1">
                          <span className="text-lg">{getTrendIcon(metric.trend)}</span>
                          <span className={`text-sm font-medium ${getStatusColor(metric.status)}`}>
                            {metric.change}
                          </span>
                        </div>
                      </div>
                      <Progress 
                        value={(metric.current / metric.target) * 100} 
                        className="h-2 mb-2" 
                      />
                      <div className="text-xs text-gray-500">
                        Target: {metric.target}
                        {metric.name.includes('Rate') ? '%' : metric.name.includes('Time') ? 'm' : ''}
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>

              {/* Quick Actions */}
              <Card>
                <CardHeader>
                  <CardTitle>Quick Optimization Actions</CardTitle>
                  <p className="text-gray-600">One-click optimizations powered by AI</p>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <Button 
                      onClick={handleRunOptimization}
                      className="bg-blue-600 hover:bg-blue-700 h-16"
                    >
                      <div className="text-center">
                        <div className="text-lg">🚀</div>
                        <div className="text-sm">Run Full Optimization</div>
                      </div>
                    </Button>
                    <Button variant="outline" className="h-16">
                      <div className="text-center">
                        <div className="text-lg">📊</div>
                        <div className="text-sm">Analyze Performance</div>
                      </div>
                    </Button>
                    <Button variant="outline" className="h-16">
                      <div className="text-center">
                        <div className="text-lg">⚡</div>
                        <div className="text-sm">Bulk Update Tags</div>
                      </div>
                    </Button>
                  </div>
                </CardContent>
              </Card>

              {/* Recent Activity */}
              <Card>
                <CardHeader>
                  <CardTitle>Recent Optimization Activity</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    <div className="flex items-center space-x-3 p-3 bg-green-50 rounded-lg">
                      <span className="text-green-600">✅</span>
                      <div className="flex-1">
                        <p className="font-medium">Thumbnail updated for "Fun Learning Songs"</p>
                        <p className="text-sm text-gray-600">CTR improved by +12% • 2 hours ago</p>
                      </div>
                    </div>
                    <div className="flex items-center space-x-3 p-3 bg-blue-50 rounded-lg">
                      <span className="text-blue-600">🔄</span>
                      <div className="flex-1">
                        <p className="font-medium">Auto-optimization running for 3 videos</p>
                        <p className="text-sm text-gray-600">Expected completion in 15 minutes</p>
                      </div>
                    </div>
                    <div className="flex items-center space-x-3 p-3 bg-yellow-50 rounded-lg">
                      <span className="text-yellow-600">⚠️</span>
                      <div className="flex-1">
                        <p className="font-medium">Low retention detected on latest upload</p>
                        <p className="text-sm text-gray-600">AI suggests content adjustment • 1 hour ago</p>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="suggestions" className="space-y-6">
              <div className="flex items-center justify-between mb-6">
                <div>
                  <h3 className="text-lg font-semibold">AI-Generated Suggestions</h3>
                  <p className="text-gray-600">Personalized recommendations based on your content performance</p>
                </div>
                <Badge className="bg-blue-100 text-blue-800">
                  {suggestions.length} Active Suggestions
                </Badge>
              </div>

              <div className="space-y-4">
                {suggestions.map((suggestion, index) => (
                  <Card key={index} className="hover:shadow-md transition-shadow">
                    <CardContent className="p-6">
                      <div className="flex items-start justify-between mb-4">
                        <div className="flex-1">
                          <div className="flex items-center space-x-3 mb-2">
                            <Badge className={getPriorityColor(suggestion.priority)}>
                              {suggestion.priority}
                            </Badge>
                            <Badge variant="outline">{suggestion.type}</Badge>
                            <div className="text-sm text-gray-600">
                              Confidence: {Math.round(suggestion.confidenceScore * 100)}%
                            </div>
                          </div>
                          <h4 className="text-lg font-semibold text-gray-900 mb-2">
                            {suggestion.title}
                          </h4>
                          <p className="text-gray-600 mb-3">{suggestion.description}</p>
                          
                          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
                            <div>
                              <span className="font-medium text-gray-700">Expected Impact:</span>
                              <div className="text-green-600 font-medium">{suggestion.expectedImpact}</div>
                            </div>
                            <div>
                              <span className="font-medium text-gray-700">Implementation:</span>
                              <div className="text-gray-900">{suggestion.implementationEffort}</div>
                            </div>
                            <div>
                              <span className="font-medium text-gray-700">Timeline:</span>
                              <div className="text-gray-900">{suggestion.timeline}</div>
                            </div>
                          </div>
                        </div>

                        <div className="flex space-x-2 ml-4">
                          <Button 
                            variant="outline" 
                            size="sm"
                            onClick={() => handleImplementSuggestion(index)}
                          >
                            📋 Details
                          </Button>
                          <Button 
                            size="sm"
                            onClick={() => handleImplementSuggestion(index)}
                          >
                            ✅ Implement
                          </Button>
                        </div>
                      </div>

                      <div className="bg-gray-50 rounded-lg p-3">
                        <div className="flex justify-between items-center">
                          <span className="text-sm text-gray-600">Confidence Score</span>
                          <span className="text-sm font-medium">{Math.round(suggestion.confidenceScore * 100)}%</span>
                        </div>
                        <Progress value={suggestion.confidenceScore * 100} className="h-2 mt-1" />
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>

            <TabsContent value="triggers" className="space-y-6">
              <div className="mb-6">
                <h3 className="text-lg font-semibold mb-2">Performance-Based Triggers</h3>
                <p className="text-gray-600">Configure automatic optimization triggers based on performance metrics</p>
              </div>

              <div className="space-y-4">
                {triggers.map((trigger) => (
                  <Card key={trigger.id} className="hover:shadow-md transition-shadow">
                    <CardContent className="p-6">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="flex items-center space-x-3 mb-2">
                            <h4 className="text-lg font-semibold text-gray-900">{trigger.name}</h4>
                            <Badge variant={trigger.enabled ? "default" : "secondary"}>
                              {trigger.enabled ? 'Active' : 'Inactive'}
                            </Badge>
                          </div>
                          <p className="text-gray-600 mb-3">{trigger.description}</p>
                          
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                            <div>
                              <span className="font-medium text-gray-700">Threshold:</span>
                              <div className="text-gray-900">{trigger.threshold}%</div>
                            </div>
                            <div>
                              <span className="font-medium text-gray-700">Check Frequency:</span>
                              <div className="text-gray-900">{trigger.frequency}</div>
                            </div>
                          </div>
                        </div>

                        <div className="flex items-center space-x-4 ml-4">
                          <Switch 
                            checked={trigger.enabled}
                            onCheckedChange={() => handleToggleTrigger(trigger.id)}
                          />
                          <Button variant="outline" size="sm">
                            ⚙️ Configure
                          </Button>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>

              <Card>
                <CardHeader>
                  <CardTitle>Trigger Performance Summary</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div className="text-center">
                      <div className="text-3xl font-bold text-green-600">127</div>
                      <div className="text-sm text-gray-600">Optimizations This Month</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-blue-600">18.5%</div>
                      <div className="text-sm text-gray-600">Avg Performance Improvement</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-purple-600">2.1h</div>
                      <div className="text-sm text-gray-600">Time Saved This Week</div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="analytics" className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                  <CardHeader>
                    <CardTitle>Optimization Impact Analysis</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      <div className="flex justify-between items-center">
                        <span className="text-sm text-gray-600">Total Views Increase</span>
                        <span className="font-bold text-green-600">+23.4%</span>
                      </div>
                      <Progress value={23.4} className="h-2" />
                      
                      <div className="flex justify-between items-center">
                        <span className="text-sm text-gray-600">Engagement Rate Boost</span>
                        <span className="font-bold text-blue-600">+15.8%</span>
                      </div>
                      <Progress value={15.8} className="h-2" />
                      
                      <div className="flex justify-between items-center">
                        <span className="text-sm text-gray-600">Click-Through Rate</span>
                        <span className="font-bold text-purple-600">+31.2%</span>
                      </div>
                      <Progress value={31.2} className="h-2" />
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader>
                    <CardTitle>Content Performance Predictions</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-3">
                      <div className="bg-green-50 border border-green-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-green-600">📈</span>
                          <span className="font-medium">Next Video Prediction</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">Expected 25K-30K views based on optimization pattern</p>
                      </div>
                      <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-blue-600">🎯</span>
                          <span className="font-medium">Trending Topic Alert</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">"Hindi nursery rhymes" trending in your region (+40% search volume)</p>
                      </div>
                      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-yellow-600">⏰</span>
                          <span className="font-medium">Optimal Upload Time</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">Best time for next upload: Tomorrow 3:30 PM IST</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>

              <Card>
                <CardHeader>
                  <CardTitle>Advanced Performance Insights</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-6">
                    <div>
                      <h4 className="font-medium text-gray-700 mb-3">Content Type Performance</h4>
                      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <div className="bg-blue-50 rounded-lg p-4">
                          <div className="text-lg font-bold text-blue-600">Educational</div>
                          <div className="text-sm text-gray-600">Avg Retention: 78%</div>
                          <div className="text-sm text-green-600">+5% this month</div>
                        </div>
                        <div className="bg-green-50 rounded-lg p-4">
                          <div className="text-lg font-bold text-green-600">Entertainment</div>
                          <div className="text-sm text-gray-600">Avg Retention: 65%</div>
                          <div className="text-sm text-red-600">-2% this month</div>
                        </div>
                        <div className="bg-purple-50 rounded-lg p-4">
                          <div className="text-lg font-bold text-purple-600">Music</div>
                          <div className="text-sm text-gray-600">Avg Retention: 85%</div>
                          <div className="text-sm text-green-600">+8% this month</div>
                        </div>
                      </div>
                    </div>

                    <div>
                      <h4 className="font-medium text-gray-700 mb-3">Audience Behavior Analysis</h4>
                      <div className="bg-gray-50 rounded-lg p-4">
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                          <div>
                            <div className="text-sm font-medium text-gray-700 mb-1">Peak Activity Hours</div>
                            <div className="text-sm text-gray-600">6PM-8PM IST (85% of engagement)</div>
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-700 mb-1">Top Geographic Region</div>
                            <div className="text-sm text-gray-600">North India (60% of views)</div>
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-700 mb-1">Device Preference</div>
                            <div className="text-sm text-gray-600">Mobile (82% of views)</div>
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-700 mb-1">Average Session</div>
                            <div className="text-sm text-gray-600">12.3 minutes</div>
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </div>
  );
}