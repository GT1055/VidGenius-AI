'use client';

import { useState, useEffect } from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Textarea } from './ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';
import { Badge } from './ui/badge';
import { Progress } from './ui/progress';

interface CrossPlatformDistributionProps {
  isOpen: boolean;
  onClose: () => void;
}

interface Platform {
  id: string;
  name: string;
  icon: string;
  color: string;
  specs: {
    videoLength: string;
    aspectRatio: string;
    resolution: string;
    fileSize: string;
  };
  features: string[];
}

interface OptimizationTemplate {
  platform: string;
  strategy: string;
  template: {
    duration: string;
    format: string;
    elements: string[];
    caption: string;
    hashtags: string;
    postingTime: string;
  };
}

const platforms: Platform[] = [
  {
    id: 'instagram_reels',
    name: 'Instagram Reels',
    icon: '📸',
    color: 'bg-pink-100 text-pink-800',
    specs: {
      videoLength: '15-90 seconds',
      aspectRatio: '9:16',
      resolution: '1080x1920px',
      fileSize: 'Max 4GB'
    },
    features: ['Trending Audio', 'AR Effects', 'Text Overlays', 'Story Integration']
  },
  {
    id: 'tiktok',
    name: 'TikTok',
    icon: '🎵',
    color: 'bg-black text-white',
    specs: {
      videoLength: '15-180 seconds',
      aspectRatio: '9:16',
      resolution: '1080x1920px',
      fileSize: 'Max 2GB'
    },
    features: ['Viral Challenges', 'Duets', 'Stitches', 'Sound Sync']
  },
  {
    id: 'youtube_shorts',
    name: 'YouTube Shorts',
    icon: '📺',
    color: 'bg-red-100 text-red-800',
    specs: {
      videoLength: '15-60 seconds',
      aspectRatio: '9:16',
      resolution: '1080x1920px',
      fileSize: 'Max 15GB'
    },
    features: ['Vertical Video', 'YouTube Music', 'Subscriptions', 'Long-form Links']
  },
  {
    id: 'instagram_story',
    name: 'Instagram Stories',
    icon: '📱',
    color: 'bg-purple-100 text-purple-800',
    specs: {
      videoLength: '1-15 seconds',
      aspectRatio: '9:16',
      resolution: '1080x1920px',
      fileSize: 'Max 4GB'
    },
    features: ['Interactive Stickers', 'Polls', 'Questions', 'Swipe Ups']
  }
];

const optimizationTemplates: OptimizationTemplate[] = [
  {
    platform: 'instagram_reels',
    strategy: 'viral_music_reel',
    template: {
      duration: '15-30 seconds',
      format: '9:16 vertical',
      elements: ['Trending audio/music', 'Quick cuts every 2-3 seconds', 'Text overlay', 'Strong hook in first 3 seconds'],
      caption: '🎵 [Hook question/statement] \\n\\n[Value/tip] \\n\\n[CTA] \\n\\n#reels #music #viral #trending',
      hashtags: '2 trending + 3 niche + 2 community hashtags',
      postingTime: 'Peak hours: 11AM, 1PM, 5PM, 7PM'
    }
  },
  {
    platform: 'tiktok',
    strategy: 'viral_challenge',
    template: {
      duration: '15-30 seconds',
      format: '9:16 vertical, quick-paced',
      elements: ['Trending challenge participation', 'Personal twist', 'Popular sounds', 'Quick transitions'],
      caption: '[Challenge context] \\n\\n[Personal angle] \\n\\n#fyp #challenge #viral #trending',
      hashtags: 'Trending challenge + personal brand + viral hashtags',
      postingTime: 'Peak engagement: 6AM, 10AM, 4PM, 7PM'
    }
  },
  {
    platform: 'youtube_shorts',
    strategy: 'tutorial_short',
    template: {
      duration: '30-60 seconds',
      format: 'Clear, tutorial-style presentation',
      elements: ['Clear value proposition', 'Step-by-step format', 'Subscribe reminder', 'Link to full tutorial'],
      caption: '[Clear title] \\n\\nQuick tutorial on [topic]. Full version on my channel! \\n\\n#shorts #tutorial #howto',
      hashtags: '#shorts + topic-specific + tutorial hashtags',
      postingTime: 'YouTube peak: 2PM, 5PM, 8PM'
    }
  }
];

const sampleDistributionPlan = {
  original_video: {
    title: 'Fun Hindi Nursery Rhymes for Kids',
    duration: '3:45',
    language: 'hindi'
  },
  adaptations: [
    {
      platform: 'instagram_reels',
      optimized_title: '🎵 मजेदार हिंदी नर्सरी राइम्स | Fun Hindi Songs for Kids',
      duration: '30s',
      key_changes: ['Added trending music', 'Quick cuts every 3s', 'Text overlay in Hindi+English'],
      expected_reach: '25K-40K views',
      confidence: 0.84
    },
    {
      platform: 'tiktok',
      optimized_title: 'बच्चों के लिए मजेदार गाने | Kids Hindi Songs 🎵',
      duration: '45s',
      key_changes: ['Added challenge hashtags', 'Trending audio sync', 'Quick transitions'],
      expected_reach: '15K-25K views',
      confidence: 0.78
    },
    {
      platform: 'youtube_shorts',
      optimized_title: 'Hindi Nursery Rhymes | Educational Songs for Kids',
      duration: '60s',
      key_changes: ['Educational focus', 'Subscribe CTA', 'Link to full video'],
      expected_reach: '30K-50K views',
      confidence: 0.89
    }
  ]
};

export default function CrossPlatformDistribution({ isOpen, onClose }: CrossPlatformDistributionProps) {
  const [activeTab, setActiveTab] = useState('overview');
  const [selectedPlatforms, setSelectedPlatforms] = useState<string[]>(['instagram_reels', 'tiktok', 'youtube_shorts']);
  const [optimizationStrategy, setOptimizationStrategy] = useState('engagement_focused');
  const [contentToOptimize, setContentToOptimize] = useState('');
  const [isOptimizing, setIsOptimizing] = useState(false);
  const [distributionPlan, setDistributionPlan] = useState(sampleDistributionPlan);

  if (!isOpen) return null;

  const handlePlatformToggle = (platformId: string) => {
    setSelectedPlatforms(prev => 
      prev.includes(platformId) 
        ? prev.filter(id => id !== platformId)
        : [...prev, platformId]
    );
  };

  const handleCreateDistributionPlan = async () => {
    try {
      setIsOptimizing(true);
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/cross-platform/create-distribution-plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          content: { title: contentToOptimize, type: 'video' },
          target_platforms: selectedPlatforms,
          priority_strategy: optimizationStrategy
        })
      });

      if (response.ok) {
        const result = await response.json();
        setDistributionPlan(result.distribution_plan);
      }
    } catch (error) {
      console.error('Error creating distribution plan:', error);
    } finally {
      setIsOptimizing(false);
    }
  };

  const handleOptimizeForPlatform = async (platform: string) => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/cross-platform/optimize-content`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          content: { title: contentToOptimize },
          target_platform: platform,
          optimization_strategy: optimizationStrategy
        })
      });

      if (response.ok) {
        const result = await response.json();
        console.log('Optimization result:', result);
      }
    } catch (error) {
      console.error('Error optimizing content:', error);
    }
  };

  const getConfidenceColor = (confidence: number) => {
    if (confidence >= 0.8) return 'text-green-600';
    if (confidence >= 0.6) return 'text-yellow-600';
    return 'text-red-600';
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-7xl w-full max-h-[90vh] overflow-hidden">
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Cross-Platform Distribution</h2>
            <p className="text-gray-600">Optimize content for Instagram, TikTok, and YouTube Shorts</p>
          </div>
          <Button variant="outline" onClick={onClose}>✕</Button>
        </div>

        <div className="p-6 overflow-y-auto max-h-[calc(90vh-100px)]">
          <Tabs value={activeTab} onValueChange={setActiveTab}>
            <TabsList className="grid w-full grid-cols-4">
              <TabsTrigger value="overview">Platform Overview</TabsTrigger>
              <TabsTrigger value="distribute">Create Distribution Plan</TabsTrigger>
              <TabsTrigger value="templates">Optimization Templates</TabsTrigger>
              <TabsTrigger value="analytics">Performance Analytics</TabsTrigger>
            </TabsList>

            <TabsContent value="overview" className="space-y-6">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {platforms.map((platform) => (
                  <Card key={platform.id} className="hover:shadow-lg transition-shadow">
                    <CardHeader className="pb-3">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span className="text-2xl">{platform.icon}</span>
                          <CardTitle className="text-lg">{platform.name}</CardTitle>
                        </div>
                        <Badge className={platform.color}>Active</Badge>
                      </div>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      <div className="space-y-2">
                        <h4 className="text-sm font-medium text-gray-700">Platform Specs</h4>
                        <div className="space-y-1 text-xs text-gray-600">
                          <div>Duration: {platform.specs.videoLength}</div>
                          <div>Ratio: {platform.specs.aspectRatio}</div>
                          <div>Resolution: {platform.specs.resolution}</div>
                          <div>Max Size: {platform.specs.fileSize}</div>
                        </div>
                      </div>

                      <div className="space-y-2">
                        <h4 className="text-sm font-medium text-gray-700">Key Features</h4>
                        <div className="flex flex-wrap gap-1">
                          {platform.features.map((feature, idx) => (
                            <Badge key={idx} variant="secondary" className="text-xs">
                              {feature}
                            </Badge>
                          ))}
                        </div>
                      </div>

                      <Button 
                        size="sm" 
                        className="w-full"
                        onClick={() => handleOptimizeForPlatform(platform.id)}
                      >
                        🚀 Optimize for {platform.name}
                      </Button>
                    </CardContent>
                  </Card>
                ))}
              </div>

              <Card>
                <CardHeader>
                  <CardTitle>Cross-Platform Performance Summary</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div className="text-center">
                      <div className="text-3xl font-bold text-blue-600">85%</div>
                      <div className="text-sm text-gray-600">Cross-Platform Reach Increase</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-green-600">3.2x</div>
                      <div className="text-sm text-gray-600">Engagement Multiplier</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-purple-600">40%</div>
                      <div className="text-sm text-gray-600">Time Saved on Content Adaptation</div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="distribute" className="space-y-6">
              <Card>
                <CardHeader>
                  <CardTitle>Create Distribution Plan</CardTitle>
                  <p className="text-gray-600">AI will optimize your content for multiple platforms automatically</p>
                </CardHeader>
                <CardContent className="space-y-6">
                  <div className="space-y-4">
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Content Title/Description
                      </label>
                      <Textarea 
                        value={contentToOptimize}
                        onChange={(e) => setContentToOptimize(e.target.value)}
                        placeholder="Enter your video title or description to optimize for multiple platforms"
                        rows={3}
                      />
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Optimization Strategy
                      </label>
                      <Select value={optimizationStrategy} onValueChange={setOptimizationStrategy}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="viral_focused">Viral Focused</SelectItem>
                          <SelectItem value="engagement_focused">Engagement Focused</SelectItem>
                          <SelectItem value="educational_focused">Educational Focused</SelectItem>
                          <SelectItem value="brand_awareness">Brand Awareness</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Target Platforms
                      </label>
                      <div className="grid grid-cols-2 gap-3">
                        {platforms.map((platform) => (
                          <label key={platform.id} className="flex items-center space-x-3 p-3 border rounded-lg cursor-pointer hover:bg-gray-50">
                            <input 
                              type="checkbox"
                              checked={selectedPlatforms.includes(platform.id)}
                              onChange={() => handlePlatformToggle(platform.id)}
                              className="rounded"
                            />
                            <span className="text-xl">{platform.icon}</span>
                            <span className="text-sm font-medium">{platform.name}</span>
                          </label>
                        ))}
                      </div>
                    </div>

                    <Button 
                      onClick={handleCreateDistributionPlan}
                      disabled={isOptimizing || !contentToOptimize.trim() || selectedPlatforms.length === 0}
                      className="w-full"
                    >
                      {isOptimizing ? '🤖 Creating Distribution Plan...' : '🚀 Create Distribution Plan'}
                    </Button>
                  </div>

                  {distributionPlan && (
                    <div className="border-t pt-6">
                      <h3 className="text-lg font-semibold mb-4">Generated Distribution Plan</h3>
                      
                      <div className="mb-4 p-4 bg-blue-50 rounded-lg">
                        <h4 className="font-medium text-blue-900">Original Content</h4>
                        <p className="text-blue-800">{distributionPlan.original_video.title}</p>
                        <div className="text-sm text-blue-600 mt-1">
                          Duration: {distributionPlan.original_video.duration} • Language: {distributionPlan.original_video.language}
                        </div>
                      </div>

                      <div className="space-y-4">
                        {distributionPlan.adaptations.map((adaptation, index) => (
                          <Card key={index}>
                            <CardContent className="p-4">
                              <div className="flex items-start justify-between mb-3">
                                <div className="flex items-center space-x-3">
                                  <span className="text-xl">
                                    {platforms.find(p => p.id === adaptation.platform)?.icon}
                                  </span>
                                  <div>
                                    <h4 className="font-medium">{adaptation.optimized_title}</h4>
                                    <p className="text-sm text-gray-600">
                                      Duration: {adaptation.duration} • Expected: {adaptation.expected_reach}
                                    </p>
                                  </div>
                                </div>
                                <Badge className={getConfidenceColor(adaptation.confidence)}>
                                  {Math.round(adaptation.confidence * 100)}% confident
                                </Badge>
                              </div>

                              <div className="space-y-2">
                                <h5 className="text-sm font-medium text-gray-700">Key Optimizations:</h5>
                                <ul className="text-sm text-gray-600 space-y-1">
                                  {adaptation.key_changes.map((change, idx) => (
                                    <li key={idx} className="flex items-center space-x-2">
                                      <span className="text-green-600">✓</span>
                                      <span>{change}</span>
                                    </li>
                                  ))}
                                </ul>
                              </div>

                              <div className="flex space-x-2 mt-4">
                                <Button size="sm" variant="outline">
                                  📋 Preview
                                </Button>
                                <Button size="sm">
                                  🚀 Generate Content
                                </Button>
                              </div>
                            </CardContent>
                          </Card>
                        ))}
                      </div>
                    </div>
                  )}
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="templates" className="space-y-6">
              <div className="space-y-6">
                {optimizationTemplates.map((template, index) => (
                  <Card key={index} className="hover:shadow-md transition-shadow">
                    <CardHeader>
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-3">
                          <span className="text-xl">
                            {platforms.find(p => p.id === template.platform)?.icon}
                          </span>
                          <div>
                            <CardTitle className="text-lg">
                              {platforms.find(p => p.id === template.platform)?.name} - {template.strategy.replace('_', ' ')}
                            </CardTitle>
                            <p className="text-gray-600 capitalize">{template.strategy.replace('_', ' ')} Strategy</p>
                          </div>
                        </div>
                        <Button size="sm">Use Template</Button>
                      </div>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        <div className="space-y-3">
                          <div>
                            <h4 className="text-sm font-medium text-gray-700 mb-1">Duration & Format</h4>
                            <p className="text-sm text-gray-600">{template.template.duration}</p>
                            <p className="text-sm text-gray-600">{template.template.format}</p>
                          </div>
                          
                          <div>
                            <h4 className="text-sm font-medium text-gray-700 mb-1">Key Elements</h4>
                            <ul className="text-sm text-gray-600 space-y-1">
                              {template.template.elements.map((element, idx) => (
                                <li key={idx} className="flex items-center space-x-2">
                                  <span className="text-blue-600">•</span>
                                  <span>{element}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        </div>

                        <div className="space-y-3">
                          <div>
                            <h4 className="text-sm font-medium text-gray-700 mb-1">Caption Template</h4>
                            <p className="text-xs bg-gray-50 p-2 rounded font-mono">
                              {template.template.caption}
                            </p>
                          </div>

                          <div>
                            <h4 className="text-sm font-medium text-gray-700 mb-1">Hashtag Strategy</h4>
                            <p className="text-sm text-gray-600">{template.template.hashtags}</p>
                          </div>

                          <div>
                            <h4 className="text-sm font-medium text-gray-700 mb-1">Optimal Posting Times</h4>
                            <p className="text-sm text-gray-600">{template.template.postingTime}</p>
                          </div>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>

            <TabsContent value="analytics" className="space-y-6">
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                  <CardHeader>
                    <CardTitle>Platform Performance Comparison</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span>📸</span>
                          <span className="text-sm">Instagram Reels</span>
                        </div>
                        <div className="text-right">
                          <div className="text-sm font-medium">6.8% engagement</div>
                          <div className="text-xs text-gray-600">1-2 posts daily</div>
                        </div>
                      </div>
                      <Progress value={68} className="h-2" />
                    </div>

                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span>🎵</span>
                          <span className="text-sm">TikTok</span>
                        </div>
                        <div className="text-right">
                          <div className="text-sm font-medium">9.2% engagement</div>
                          <div className="text-xs text-gray-600">2-3 posts daily</div>
                        </div>
                      </div>
                      <Progress value={92} className="h-2" />
                    </div>

                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span>📺</span>
                          <span className="text-sm">YouTube Shorts</span>
                        </div>
                        <div className="text-right">
                          <div className="text-sm font-medium">4.5% engagement</div>
                          <div className="text-xs text-gray-600">1 post daily</div>
                        </div>
                      </div>
                      <Progress value={45} className="h-2" />
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader>
                    <CardTitle>Cross-Platform Insights</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="space-y-3">
                      <div className="bg-green-50 border border-green-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-green-600">📈</span>
                          <span className="font-medium">Content Repurposing</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">85% effectiveness across platforms</p>
                      </div>

                      <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-blue-600">👥</span>
                          <span className="font-medium">Audience Growth</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">+40% follower growth with cross-promotion</p>
                      </div>

                      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-3">
                        <div className="flex items-center space-x-2">
                          <span className="text-yellow-600">🔄</span>
                          <span className="font-medium">Platform Synergy</span>
                        </div>
                        <p className="text-sm text-gray-600 mt-1">Instagram → TikTok conversion: 18%</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>

              <Card>
                <CardHeader>
                  <CardTitle>Trending Insights</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div>
                      <h4 className="font-medium text-gray-700 mb-3">Current Trends</h4>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between text-sm">
                          <span>Educational content</span>
                          <Badge className="bg-green-100 text-green-800">+45%</Badge>
                        </div>
                        <div className="flex items-center justify-between text-sm">
                          <span>Behind-the-scenes</span>
                          <Badge className="bg-green-100 text-green-800">+60%</Badge>
                        </div>
                        <div className="flex items-center justify-between text-sm">
                          <span>User-generated content</span>
                          <Badge className="bg-green-100 text-green-800">+35%</Badge>
                        </div>
                      </div>
                    </div>

                    <div>
                      <h4 className="font-medium text-gray-700 mb-3">Format Trends</h4>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between text-sm">
                          <span>Vertical video dominance</span>
                          <Badge className="bg-blue-100 text-blue-800">Rising</Badge>
                        </div>
                        <div className="flex items-center justify-between text-sm">
                          <span>15-30s optimal length</span>
                          <Badge className="bg-blue-100 text-blue-800">Stable</Badge>
                        </div>
                        <div className="flex items-center justify-between text-sm">
                          <span>Interactive elements</span>
                          <Badge className="bg-blue-100 text-blue-800">+300%</Badge>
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