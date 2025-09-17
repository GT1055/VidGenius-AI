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

interface PlaylistManagerProps {
  isOpen: boolean;
  onClose: () => void;
}

interface PlaylistData {
  id: string;
  title: string;
  description: string;
  videoCount: number;
  totalViews: number;
  avgRetention: number;
  contentFlow: string;
  performance: 'excellent' | 'good' | 'needs_improvement';
  lastOptimized: string;
}

interface ContentFlowStrategy {
  id: string;
  name: string;
  description: string;
  bestFor: string[];
  expectedRetention: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
}

const contentFlowStrategies: ContentFlowStrategy[] = [
  {
    id: 'hook_first',
    name: 'Hook First',
    description: 'Start with your most engaging content to maximize retention',
    bestFor: ['High-energy content', 'Entertainment', 'Music'],
    expectedRetention: '85-95%',
    difficulty: 'Easy'
  },
  {
    id: 'gradual_build',
    name: 'Gradual Build', 
    description: 'Build engagement gradually from moderate to high-performing content',
    bestFor: ['Educational content', 'Tutorials', 'Long-form content'],
    expectedRetention: '75-85%',
    difficulty: 'Medium'
  },
  {
    id: 'alternating',
    name: 'Alternating Energy',
    description: 'Alternate between high and moderate energy content',
    bestFor: ['Mixed content', 'Variety shows', 'Music mixes'],
    expectedRetention: '80-90%',
    difficulty: 'Medium'
  },
  {
    id: 'story_arc',
    name: 'Story Arc',
    description: 'Arrange content in a narrative progression',
    bestFor: ['Series content', 'Storytelling', 'Documentary-style'],
    expectedRetention: '85-95%',
    difficulty: 'Hard'
  },
  {
    id: 'performance_based',
    name: 'Performance Based',
    description: 'Order by video performance metrics (VIQ score)',
    bestFor: ['All content types', 'Maximum views', 'Discovery'],
    expectedRetention: '70-85%',
    difficulty: 'Easy'
  }
];

const samplePlaylists: PlaylistData[] = [
  {
    id: '1',
    title: 'Top Music Hits Collection',
    description: 'Best performing music videos optimized for engagement',
    videoCount: 25,
    totalViews: 1250000,
    avgRetention: 88.5,
    contentFlow: 'alternating',
    performance: 'excellent',
    lastOptimized: '2 hours ago'
  },
  {
    id: '2',
    title: 'Educational Tutorial Series',
    description: 'Step-by-step learning content with gradual complexity',
    videoCount: 15,
    totalViews: 890000,
    avgRetention: 76.2,
    contentFlow: 'gradual_build',
    performance: 'good',
    lastOptimized: '1 day ago'
  },
  {
    id: '3',
    title: 'Entertainment Mix',
    description: 'High-energy content for maximum engagement',
    videoCount: 20,
    totalViews: 2100000,
    avgRetention: 92.1,
    contentFlow: 'hook_first',
    performance: 'excellent',
    lastOptimized: '3 hours ago'
  }
];

export default function PlaylistManager({ isOpen, onClose }: PlaylistManagerProps) {
  const [activeTab, setActiveTab] = useState('overview');
  const [playlists, setPlaylists] = useState<PlaylistData[]>(samplePlaylists);
  const [selectedPlaylist, setSelectedPlaylist] = useState<PlaylistData | null>(null);
  const [isCreating, setIsCreating] = useState(false);
  const [newPlaylist, setNewPlaylist] = useState({
    title: '',
    description: '',
    playlistType: 'topical',
    contentFlow: 'hook_first',
    maxVideos: 20,
    targetAudience: 'general',
    language: 'english',
    includeShorts: true,
    performanceThreshold: 0.7
  });

  if (!isOpen) return null;

  const getPerformanceColor = (performance: string) => {
    switch (performance) {
      case 'excellent': return 'text-green-600 bg-green-100';
      case 'good': return 'text-blue-600 bg-blue-100';
      case 'needs_improvement': return 'text-yellow-600 bg-yellow-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const getDifficultyColor = (difficulty: string) => {
    switch (difficulty) {
      case 'Easy': return 'text-green-600 bg-green-100';
      case 'Medium': return 'text-yellow-600 bg-yellow-100';
      case 'Hard': return 'text-red-600 bg-red-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const handleCreatePlaylist = async () => {
    try {
      setIsCreating(true);
      const response = await fetch('/api/playlists/create-smart-playlist', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...newPlaylist,
          channel_id: 'demo_channel'
        })
      });
      
      if (response.ok) {
        const result = await response.json();
        console.log('Playlist created:', result);
        // Refresh playlists
        setNewPlaylist({
          title: '',
          description: '',
          playlistType: 'topical',
          contentFlow: 'hook_first',
          maxVideos: 20,
          targetAudience: 'general',
          language: 'english',
          includeShorts: true,
          performanceThreshold: 0.7
        });
        setActiveTab('overview');
      }
    } catch (error) {
      console.error('Error creating playlist:', error);
    } finally {
      setIsCreating(false);
    }
  };

  const handleOptimizePlaylist = async (playlistId: string) => {
    try {
      const response = await fetch('/api/playlists/optimize-playlist', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          playlist_id: playlistId,
          optimization_goals: ['engagement', 'retention', 'discovery']
        })
      });
      
      if (response.ok) {
        const result = await response.json();
        console.log('Playlist optimized:', result);
        // Update playlist data
      }
    } catch (error) {
      console.error('Error optimizing playlist:', error);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-6xl w-full max-h-[90vh] overflow-hidden">
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Smart Playlist Manager</h2>
            <p className="text-gray-600">AI-powered playlist creation and optimization</p>
          </div>
          <Button variant="outline" onClick={onClose}>✕</Button>
        </div>

        <div className="p-6 overflow-y-auto max-h-[calc(90vh-100px)]">
          <Tabs value={activeTab} onValueChange={setActiveTab}>
            <TabsList className="grid w-full grid-cols-4">
              <TabsTrigger value="overview">Playlist Overview</TabsTrigger>
              <TabsTrigger value="create">Create Smart Playlist</TabsTrigger>
              <TabsTrigger value="strategies">Content Flow Strategies</TabsTrigger>
              <TabsTrigger value="analytics">Performance Analytics</TabsTrigger>
            </TabsList>

            <TabsContent value="overview" className="space-y-6">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <Card>
                  <CardHeader className="pb-2">
                    <CardTitle className="text-lg">Total Playlists</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-3xl font-bold text-blue-600">{playlists.length}</div>
                    <p className="text-sm text-gray-600 mt-1">Active playlists</p>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader className="pb-2">
                    <CardTitle className="text-lg">Total Videos</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-3xl font-bold text-green-600">
                      {playlists.reduce((sum, p) => sum + p.videoCount, 0)}
                    </div>
                    <p className="text-sm text-gray-600 mt-1">Across all playlists</p>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader className="pb-2">
                    <CardTitle className="text-lg">Avg Retention</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-3xl font-bold text-purple-600">
                      {Math.round(playlists.reduce((sum, p) => sum + p.avgRetention, 0) / playlists.length)}%
                    </div>
                    <p className="text-sm text-gray-600 mt-1">Average across playlists</p>
                  </CardContent>
                </Card>
              </div>

              <div className="space-y-4">
                {playlists.map((playlist) => (
                  <Card key={playlist.id} className="hover:shadow-md transition-shadow">
                    <CardContent className="p-6">
                      <div className="flex items-start justify-between mb-4">
                        <div className="flex-1">
                          <h3 className="text-xl font-semibold text-gray-900 mb-2">{playlist.title}</h3>
                          <p className="text-gray-600 mb-3">{playlist.description}</p>
                          
                          <div className="flex items-center space-x-4 mb-3">
                            <Badge variant="secondary">{playlist.videoCount} videos</Badge>
                            <Badge variant="secondary">{playlist.totalViews.toLocaleString()} views</Badge>
                            <Badge className={getPerformanceColor(playlist.performance)}>
                              {playlist.performance.replace('_', ' ')}
                            </Badge>
                          </div>

                          <div className="flex items-center space-x-6 text-sm text-gray-600">
                            <span>Content Flow: <strong>{contentFlowStrategies.find(s => s.id === playlist.contentFlow)?.name}</strong></span>
                            <span>Retention: <strong>{playlist.avgRetention}%</strong></span>
                            <span>Optimized: {playlist.lastOptimized}</span>
                          </div>
                        </div>

                        <div className="flex space-x-2 ml-4">
                          <Button 
                            variant="outline" 
                            size="sm"
                            onClick={() => setSelectedPlaylist(playlist)}
                          >
                            📊 Analytics
                          </Button>
                          <Button 
                            variant="default" 
                            size="sm"
                            onClick={() => handleOptimizePlaylist(playlist.id)}
                          >
                            ⚡ Optimize
                          </Button>
                        </div>
                      </div>

                      <div className="space-y-2">
                        <div className="flex justify-between text-sm">
                          <span>Retention Rate</span>
                          <span>{playlist.avgRetention}%</span>
                        </div>
                        <Progress value={playlist.avgRetention} className="h-2" />
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>

            <TabsContent value="create" className="space-y-6">
              <Card>
                <CardHeader>
                  <CardTitle>Create Smart Playlist</CardTitle>
                  <p className="text-gray-600">AI will analyze your content and create optimized playlists</p>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Playlist Title</label>
                      <Input 
                        value={newPlaylist.title}
                        onChange={(e) => setNewPlaylist({...newPlaylist, title: e.target.value})}
                        placeholder="Enter playlist title"
                      />
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Playlist Type</label>
                      <Select value={newPlaylist.playlistType} onValueChange={(value) => setNewPlaylist({...newPlaylist, playlistType: value})}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="topical">Topical</SelectItem>
                          <SelectItem value="performance">Performance</SelectItem>
                          <SelectItem value="trending">Trending</SelectItem>
                          <SelectItem value="seasonal">Seasonal</SelectItem>
                          <SelectItem value="audience">Audience</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Content Flow Strategy</label>
                      <Select value={newPlaylist.contentFlow} onValueChange={(value) => setNewPlaylist({...newPlaylist, contentFlow: value})}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          {contentFlowStrategies.map((strategy) => (
                            <SelectItem key={strategy.id} value={strategy.id}>
                              {strategy.name}
                            </SelectItem>
                          ))}
                        </SelectContent>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Max Videos</label>
                      <Input 
                        type="number"
                        value={newPlaylist.maxVideos}
                        onChange={(e) => setNewPlaylist({...newPlaylist, maxVideos: parseInt(e.target.value)})}
                        min="5"
                        max="50"
                      />
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Target Audience</label>
                      <Select value={newPlaylist.targetAudience} onValueChange={(value) => setNewPlaylist({...newPlaylist, targetAudience: value})}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="general">General</SelectItem>
                          <SelectItem value="kids">Kids</SelectItem>
                          <SelectItem value="teens">Teens</SelectItem>
                          <SelectItem value="adults">Adults</SelectItem>
                          <SelectItem value="education">Education</SelectItem>
                          <SelectItem value="music">Music</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">Language</label>
                      <Select value={newPlaylist.language} onValueChange={(value) => setNewPlaylist({...newPlaylist, language: value})}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="english">English</SelectItem>
                          <SelectItem value="hindi">Hindi</SelectItem>
                          <SelectItem value="punjabi">Punjabi</SelectItem>
                          <SelectItem value="tamil">Tamil</SelectItem>
                          <SelectItem value="telugu">Telugu</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Description</label>
                    <Textarea 
                      value={newPlaylist.description}
                      onChange={(e) => setNewPlaylist({...newPlaylist, description: e.target.value})}
                      placeholder="Describe your playlist goals and target audience"
                      rows={3}
                    />
                  </div>

                  <div className="flex items-center space-x-6">
                    <label className="flex items-center space-x-2">
                      <input 
                        type="checkbox" 
                        checked={newPlaylist.includeShorts}
                        onChange={(e) => setNewPlaylist({...newPlaylist, includeShorts: e.target.checked})}
                        className="rounded"
                      />
                      <span className="text-sm">Include YouTube Shorts</span>
                    </label>

                    <div className="flex items-center space-x-2">
                      <span className="text-sm text-gray-700">Performance Threshold:</span>
                      <Input 
                        type="number" 
                        step="0.1"
                        min="0.1"
                        max="1.0"
                        value={newPlaylist.performanceThreshold}
                        onChange={(e) => setNewPlaylist({...newPlaylist, performanceThreshold: parseFloat(e.target.value)})}
                        className="w-20"
                      />
                    </div>
                  </div>

                  <Button 
                    onClick={handleCreatePlaylist} 
                    disabled={isCreating || !newPlaylist.title.trim()}
                    className="w-full"
                  >
                    {isCreating ? '🤖 Creating Smart Playlist...' : '🚀 Create Smart Playlist'}
                  </Button>
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="strategies" className="space-y-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {contentFlowStrategies.map((strategy) => (
                  <Card key={strategy.id} className="hover:shadow-md transition-shadow">
                    <CardHeader>
                      <div className="flex items-center justify-between">
                        <CardTitle className="text-lg">{strategy.name}</CardTitle>
                        <Badge className={getDifficultyColor(strategy.difficulty)}>
                          {strategy.difficulty}
                        </Badge>
                      </div>
                    </CardHeader>
                    <CardContent>
                      <p className="text-gray-600 mb-4">{strategy.description}</p>
                      
                      <div className="space-y-3">
                        <div>
                          <h4 className="text-sm font-medium text-gray-700 mb-1">Best For:</h4>
                          <div className="flex flex-wrap gap-1">
                            {strategy.bestFor.map((item, idx) => (
                              <Badge key={idx} variant="secondary" className="text-xs">{item}</Badge>
                            ))}
                          </div>
                        </div>

                        <div>
                          <h4 className="text-sm font-medium text-gray-700 mb-1">Expected Retention:</h4>
                          <Badge variant="outline" className="text-green-600">{strategy.expectedRetention}</Badge>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>

            <TabsContent value="analytics" className="space-y-6">
              {selectedPlaylist ? (
                <Card>
                  <CardHeader>
                    <CardTitle>Analytics: {selectedPlaylist.title}</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                      <div className="space-y-2">
                        <h4 className="font-medium text-gray-700">Total Views</h4>
                        <div className="text-2xl font-bold text-blue-600">
                          {selectedPlaylist.totalViews.toLocaleString()}
                        </div>
                      </div>
                      <div className="space-y-2">
                        <h4 className="font-medium text-gray-700">Average Retention</h4>
                        <div className="text-2xl font-bold text-green-600">
                          {selectedPlaylist.avgRetention}%
                        </div>
                      </div>
                      <div className="space-y-2">
                        <h4 className="font-medium text-gray-700">Videos Count</h4>
                        <div className="text-2xl font-bold text-purple-600">
                          {selectedPlaylist.videoCount}
                        </div>
                      </div>
                    </div>

                    <div className="mt-6">
                      <h4 className="font-medium text-gray-700 mb-3">Optimization Suggestions</h4>
                      <div className="space-y-2">
                        <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
                          <div className="flex items-center space-x-2">
                            <span className="text-blue-600">📈</span>
                            <span className="font-medium">Move high-performing video to position 2</span>
                          </div>
                          <p className="text-sm text-gray-600 mt-1">Expected improvement: +12% retention</p>
                        </div>
                        <div className="bg-green-50 border border-green-200 rounded-lg p-3">
                          <div className="flex items-center space-x-2">
                            <span className="text-green-600">✨</span>
                            <span className="font-medium">Add similar content to strengthen theme</span>
                          </div>
                          <p className="text-sm text-gray-600 mt-1">Expected improvement: +8% session duration</p>
                        </div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ) : (
                <Card>
                  <CardContent className="text-center py-12">
                    <div className="text-gray-400 text-lg mb-2">📊</div>
                    <h3 className="text-lg font-medium text-gray-700 mb-2">Select a Playlist</h3>
                    <p className="text-gray-600">Choose a playlist from the overview tab to view detailed analytics</p>
                  </CardContent>
                </Card>
              )}
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </div>
  );
}