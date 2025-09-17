'use client';

import { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../../components/ui/card';
import { Button } from '../../components/ui/button';
import { Input } from '../../components/ui/input';
import { Textarea } from '../../components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '../../components/ui/select';
import { Badge } from '../../components/ui/badge';
import { Progress } from '../../components/ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../../components/ui/tabs';
import BulkOperationsDashboard from '../../components/BulkOperationsDashboard';

interface BulkOperation {
  id: string;
  type: string;
  status: 'pending' | 'processing' | 'completed' | 'failed' | 'cancelled';
  progress: number;
  totalVideos: number;
  processedVideos: number;
  successfulOperations: number;
  failedOperations: number;
  startedAt: string;
  estimatedCompletion?: string;
  results?: any;
}

interface VideoSelection {
  id: string;
  title: string;
  thumbnail: string;
  selected: boolean;
  platform: 'YouTube' | 'Instagram' | 'TikTok' | 'Facebook';
  language: string;
}

const sampleVideos: VideoSelection[] = [
  {
    id: 'vid1',
    title: 'Amazing nursery rhymes for kids - Fun Learning',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    selected: false,
    platform: 'YouTube',
    language: 'english'
  },
  {
    id: 'vid2',
    title: 'बच्चों के लिए अद्भुत नर्सरी छंद - मजेदार शिक्षा',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    selected: false,
    platform: 'YouTube',
    language: 'hindi'
  },
  {
    id: 'vid3',
    title: 'ਬੱਚਿਆਂ ਲਈ ਮਜ਼ੇਦਾਰ ਨਰਸਰੀ ਛੰਦ - ਸਿੱਖਣ',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    selected: false,
    platform: 'YouTube',
    language: 'punjabi'
  },
  {
    id: 'vid4',
    title: 'Instagram Reel - Indian Music Mix',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    selected: false,
    platform: 'Instagram',
    language: 'hindi'
  }
];

export default function BulkOperations() {
  const [videos, setVideos] = useState<VideoSelection[]>(sampleVideos);
  const [activeOperations, setActiveOperations] = useState<BulkOperation[]>([]);
  const [selectedOperation, setSelectedOperation] = useState<string>('');
  const [operationConfig, setOperationConfig] = useState<any>({});
  const [isProcessing, setIsProcessing] = useState(false);

  // Video selection functions
  const toggleVideoSelection = (videoId: string) => {
    setVideos(prev => prev.map(video => 
      video.id === videoId 
        ? { ...video, selected: !video.selected }
        : video
    ));
  };

  const selectAllVideos = () => {
    setVideos(prev => prev.map(video => ({ ...video, selected: true })));
  };

  const deselectAllVideos = () => {
    setVideos(prev => prev.map(video => ({ ...video, selected: false })));
  };

  const getSelectedVideos = () => videos.filter(video => video.selected);

  // Mock API calls
  const startBulkOperation = async () => {
    const selectedVideos = getSelectedVideos();
    if (selectedVideos.length === 0 || !selectedOperation) return;

    setIsProcessing(true);
    
    const operationId = `op_${Date.now()}`;
    const newOperation: BulkOperation = {
      id: operationId,
      type: selectedOperation,
      status: 'processing',
      progress: 0,
      totalVideos: selectedVideos.length,
      processedVideos: 0,
      successfulOperations: 0,
      failedOperations: 0,
      startedAt: new Date().toISOString(),
      estimatedCompletion: new Date(Date.now() + selectedVideos.length * 2000).toISOString()
    };

    setActiveOperations(prev => [...prev, newOperation]);

    // Simulate progress
    const progressInterval = setInterval(() => {
      setActiveOperations(prev => prev.map(op => {
        if (op.id === operationId && op.progress < 100) {
          const newProgress = Math.min(op.progress + 10, 100);
          return {
            ...op,
            progress: newProgress,
            processedVideos: Math.floor((newProgress / 100) * op.totalVideos),
            successfulOperations: Math.floor((newProgress / 100) * op.totalVideos * 0.9),
            failedOperations: Math.floor((newProgress / 100) * op.totalVideos * 0.1),
            status: newProgress === 100 ? 'completed' : 'processing'
          };
        }
        return op;
      }));
    }, 500);

    setTimeout(() => {
      clearInterval(progressInterval);
      setIsProcessing(false);
    }, selectedVideos.length * 500);
  };

  const getOperationIcon = (type: string) => {
    const icons: { [key: string]: string } = {
      'seo_optimization': '🔍',
      'thumbnail_generation': '🖼️',
      'title_optimization': '📝',
      'description_update': '📋',
      'tag_optimization': '🏷️',
      'playlist_creation': '📋',
      'ab_testing': '🧪',
      'bulk_seo': '⚡',
      'analytics_report': '📊',
      'translation': '🌐'
    };
    return icons[type] || '⚙️';
  };

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: string } = {
      'pending': 'bg-gray-100 text-gray-800',
      'processing': 'bg-blue-100 text-blue-800',
      'completed': 'bg-green-100 text-green-800',
      'failed': 'bg-red-100 text-red-800',
      'cancelled': 'bg-yellow-100 text-yellow-800'
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-4">
              <a href="/" className="text-2xl font-bold text-gray-900 hover:text-blue-600">
                VidGenius AI
              </a>
              <span className="text-sm text-gray-500">/ Bulk Operations</span>
            </div>
            
            <div className="flex items-center space-x-3">
              <Badge variant="outline" className="text-sm">
                {getSelectedVideos().length} videos selected
              </Badge>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Tabs defaultValue="dashboard" className="space-y-6">
          <TabsList className="grid w-full grid-cols-4">
            <TabsTrigger value="dashboard">📊 Dashboard</TabsTrigger>
            <TabsTrigger value="operations">🚀 New Operations</TabsTrigger>
            <TabsTrigger value="active">⚡ Active Operations</TabsTrigger>
            <TabsTrigger value="history">📋 History</TabsTrigger>
          </TabsList>

          {/* Dashboard Tab */}
          <TabsContent value="dashboard">
            <BulkOperationsDashboard />
          </TabsContent>

          {/* New Operations Tab */}
          <TabsContent value="operations" className="space-y-6">
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* Video Selection Panel */}
              <div className="lg:col-span-2">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center justify-between">
                      📺 Select Videos
                      <div className="space-x-2">
                        <Button variant="outline" size="sm" onClick={selectAllVideos}>
                          Select All
                        </Button>
                        <Button variant="outline" size="sm" onClick={deselectAllVideos}>
                          Clear All
                        </Button>
                      </div>
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                      {videos.map((video) => (
                        <div 
                          key={video.id}
                          className={`border-2 rounded-lg p-4 cursor-pointer transition-all ${
                            video.selected 
                              ? 'border-blue-500 bg-blue-50' 
                              : 'border-gray-200 hover:border-gray-300'
                          }`}
                          onClick={() => toggleVideoSelection(video.id)}
                        >
                          <div className="flex items-start space-x-3">
                            <div className="flex-shrink-0">
                              <div className={`w-4 h-4 rounded border-2 flex items-center justify-center ${
                                video.selected ? 'bg-blue-500 border-blue-500' : 'border-gray-300'
                              }`}>
                                {video.selected && <span className="text-white text-xs">✓</span>}
                              </div>
                            </div>
                            <div className="flex-1 min-w-0">
                              <img 
                                src={video.thumbnail} 
                                alt={video.title}
                                className="w-full h-24 object-cover rounded mb-2"
                              />
                              <h4 className="text-sm font-medium text-gray-900 line-clamp-2 mb-1">
                                {video.title}
                              </h4>
                              <div className="flex items-center space-x-2">
                                <Badge variant="outline" className="text-xs">
                                  {video.platform}
                                </Badge>
                                <Badge variant="outline" className="text-xs">
                                  {video.language}
                                </Badge>
                              </div>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              </div>

              {/* Operations Panel */}
              <div>
                <Card>
                  <CardHeader>
                    <CardTitle>⚙️ Configure Operation</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div>
                      <label className="text-sm font-medium text-gray-700 mb-2 block">
                        Operation Type
                      </label>
                      <Select value={selectedOperation} onValueChange={setSelectedOperation}>
                        <SelectTrigger>
                          <SelectValue placeholder="Choose operation..." />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="bulk_seo">🔍 Bulk SEO Optimization</SelectItem>
                          <SelectItem value="seo_optimization">⚡ Individual SEO</SelectItem>
                          <SelectItem value="thumbnail_generation">🖼️ Thumbnail Generation</SelectItem>
                          <SelectItem value="title_optimization">📝 Title Optimization</SelectItem>
                          <SelectItem value="description_update">📋 Description Update</SelectItem>
                          <SelectItem value="tag_optimization">🏷️ Tag Optimization</SelectItem>
                          <SelectItem value="playlist_creation">📋 Playlist Creation</SelectItem>
                          <SelectItem value="ab_testing">🧪 A/B Testing Setup</SelectItem>
                          <SelectItem value="translation">🌐 Multi-language Translation</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>

                    {/* Dynamic Configuration based on operation type */}
                    {selectedOperation === 'bulk_seo' && (
                      <div className="space-y-3">
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Target Keywords
                          </label>
                          <Input 
                            placeholder="e.g. nursery rhymes, kids education"
                            onChange={(e) => setOperationConfig(prev => ({
                              ...prev, 
                              target_keywords: e.target.value.split(',').map(k => k.trim())
                            }))}
                          />
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Target Platform
                          </label>
                          <Select onValueChange={(value) => setOperationConfig(prev => ({...prev, platform: value}))}>
                            <SelectTrigger>
                              <SelectValue placeholder="Select platform..." />
                            </SelectTrigger>
                            <SelectContent>
                              <SelectItem value="YouTube">YouTube</SelectItem>
                              <SelectItem value="Instagram">Instagram</SelectItem>
                              <SelectItem value="TikTok">TikTok</SelectItem>
                              <SelectItem value="Facebook">Facebook</SelectItem>
                            </SelectContent>
                          </Select>
                        </div>
                        <div className="flex items-center space-x-2">
                          <input 
                            type="checkbox" 
                            id="ai_enhancement"
                            onChange={(e) => setOperationConfig(prev => ({...prev, ai_enhancement: e.target.checked}))}
                          />
                          <label htmlFor="ai_enhancement" className="text-sm text-gray-700">
                            Enable AI Enhancement
                          </label>
                        </div>
                        <div className="flex items-center space-x-2">
                          <input 
                            type="checkbox" 
                            id="cultural_adaptation"
                            onChange={(e) => setOperationConfig(prev => ({...prev, cultural_adaptation: e.target.checked}))}
                          />
                          <label htmlFor="cultural_adaptation" className="text-sm text-gray-700">
                            Indian Market Localization
                          </label>
                        </div>
                      </div>
                    )}

                    {selectedOperation === 'playlist_creation' && (
                      <div className="space-y-3">
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Playlist Name
                          </label>
                          <Input 
                            placeholder="e.g. Best Kids Songs Collection"
                            onChange={(e) => setOperationConfig(prev => ({...prev, name: e.target.value}))}
                          />
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Description
                          </label>
                          <Textarea 
                            placeholder="Describe your playlist..."
                            onChange={(e) => setOperationConfig(prev => ({...prev, description: e.target.value}))}
                          />
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Target Audience
                          </label>
                          <Select onValueChange={(value) => setOperationConfig(prev => ({...prev, target_audience: value}))}>
                            <SelectTrigger>
                              <SelectValue placeholder="Select audience..." />
                            </SelectTrigger>
                            <SelectContent>
                              <SelectItem value="kids">Kids (2-8 years)</SelectItem>
                              <SelectItem value="children">Children (8-12 years)</SelectItem>
                              <SelectItem value="teens">Teens (13-17 years)</SelectItem>
                              <SelectItem value="adults">Adults (18+ years)</SelectItem>
                              <SelectItem value="general">General Audience</SelectItem>
                            </SelectContent>
                          </Select>
                        </div>
                      </div>
                    )}

                    {selectedOperation === 'ab_testing' && (
                      <div className="space-y-3">
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Test Duration (days)
                          </label>
                          <Input 
                            type="number" 
                            placeholder="14"
                            onChange={(e) => setOperationConfig(prev => ({...prev, test_duration: parseInt(e.target.value)}))}
                          />
                        </div>
                        <div>
                          <label className="text-sm font-medium text-gray-700 mb-1 block">
                            Traffic Split (%)
                          </label>
                          <Input 
                            type="number" 
                            placeholder="50"
                            max="100"
                            onChange={(e) => setOperationConfig(prev => ({...prev, traffic_split: parseInt(e.target.value)}))}
                          />
                        </div>
                        <div className="flex items-center space-x-2">
                          <input 
                            type="checkbox" 
                            id="statistical_significance"
                            onChange={(e) => setOperationConfig(prev => ({...prev, statistical_significance: e.target.checked}))}
                          />
                          <label htmlFor="statistical_significance" className="text-sm text-gray-700">
                            Wait for Statistical Significance
                          </label>
                        </div>
                      </div>
                    )}

                    <Button 
                      className="w-full" 
                      onClick={startBulkOperation}
                      disabled={getSelectedVideos().length === 0 || !selectedOperation || isProcessing}
                    >
                      {isProcessing ? (
                        <>
                          <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                          Starting Operation...
                        </>
                      ) : (
                        <>
                          {getOperationIcon(selectedOperation)} Start Operation
                        </>
                      )}
                    </Button>

                    {getSelectedVideos().length > 0 && selectedOperation && (
                      <div className="text-sm text-gray-600 bg-blue-50 p-3 rounded-lg">
                        <p className="font-medium">Operation Preview:</p>
                        <p>• {getSelectedVideos().length} videos selected</p>
                        <p>• Operation: {selectedOperation.replace('_', ' ').toUpperCase()}</p>
                        <p>• Estimated time: {getSelectedVideos().length * 2} seconds</p>
                      </div>
                    )}
                  </CardContent>
                </Card>
              </div>
            </div>
          </TabsContent>

          {/* Active Operations Tab */}
          <TabsContent value="active" className="space-y-4">
            {activeOperations.filter(op => op.status === 'processing').length === 0 ? (
              <Card>
                <CardContent className="flex items-center justify-center py-12">
                  <div className="text-center">
                    <div className="text-4xl mb-4">💤</div>
                    <h3 className="text-lg font-medium text-gray-900 mb-2">No Active Operations</h3>
                    <p className="text-gray-600">Start a bulk operation to see progress here.</p>
                  </div>
                </CardContent>
              </Card>
            ) : (
              <div className="space-y-4">
                {activeOperations.filter(op => op.status === 'processing').map((operation) => (
                  <Card key={operation.id}>
                    <CardContent className="p-6">
                      <div className="flex items-center justify-between mb-4">
                        <div className="flex items-center space-x-3">
                          <span className="text-2xl">{getOperationIcon(operation.type)}</span>
                          <div>
                            <h3 className="font-semibold text-gray-900">
                              {operation.type.replace('_', ' ').toUpperCase()}
                            </h3>
                            <p className="text-sm text-gray-600">
                              Operation ID: {operation.id}
                            </p>
                          </div>
                        </div>
                        <Badge className={getStatusColor(operation.status)}>
                          {operation.status.toUpperCase()}
                        </Badge>
                      </div>
                      
                      <div className="space-y-3">
                        <div className="flex items-center justify-between text-sm">
                          <span className="text-gray-600">Progress</span>
                          <span className="font-medium">{operation.progress}%</span>
                        </div>
                        <Progress value={operation.progress} className="h-2" />
                        
                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                          <div>
                            <span className="text-gray-600 block">Total Videos</span>
                            <span className="font-medium">{operation.totalVideos}</span>
                          </div>
                          <div>
                            <span className="text-gray-600 block">Processed</span>
                            <span className="font-medium">{operation.processedVideos}</span>
                          </div>
                          <div>
                            <span className="text-gray-600 block">Successful</span>
                            <span className="font-medium text-green-600">{operation.successfulOperations}</span>
                          </div>
                          <div>
                            <span className="text-gray-600 block">Failed</span>
                            <span className="font-medium text-red-600">{operation.failedOperations}</span>
                          </div>
                        </div>
                        
                        {operation.estimatedCompletion && (
                          <div className="text-sm text-gray-600">
                            Estimated completion: {new Date(operation.estimatedCompletion).toLocaleTimeString()}
                          </div>
                        )}
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            )}
          </TabsContent>

          {/* History Tab */}
          <TabsContent value="history" className="space-y-4">
            {activeOperations.filter(op => op.status !== 'processing').length === 0 ? (
              <Card>
                <CardContent className="flex items-center justify-center py-12">
                  <div className="text-center">
                    <div className="text-4xl mb-4">📋</div>
                    <h3 className="text-lg font-medium text-gray-900 mb-2">No Operation History</h3>
                    <p className="text-gray-600">Completed operations will appear here.</p>
                  </div>
                </CardContent>
              </Card>
            ) : (
              <div className="space-y-4">
                {activeOperations.filter(op => op.status !== 'processing').map((operation) => (
                  <Card key={operation.id}>
                    <CardContent className="p-6">
                      <div className="flex items-center justify-between mb-4">
                        <div className="flex items-center space-x-3">
                          <span className="text-2xl">{getOperationIcon(operation.type)}</span>
                          <div>
                            <h3 className="font-semibold text-gray-900">
                              {operation.type.replace('_', ' ').toUpperCase()}
                            </h3>
                            <p className="text-sm text-gray-600">
                              Completed: {new Date(operation.startedAt).toLocaleString()}
                            </p>
                          </div>
                        </div>
                        <Badge className={getStatusColor(operation.status)}>
                          {operation.status.toUpperCase()}
                        </Badge>
                      </div>
                      
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                        <div>
                          <span className="text-gray-600 block">Total Videos</span>
                          <span className="font-medium">{operation.totalVideos}</span>
                        </div>
                        <div>
                          <span className="text-gray-600 block">Successful</span>
                          <span className="font-medium text-green-600">{operation.successfulOperations}</span>
                        </div>
                        <div>
                          <span className="text-gray-600 block">Failed</span>
                          <span className="font-medium text-red-600">{operation.failedOperations}</span>
                        </div>
                        <div>
                          <span className="text-gray-600 block">Success Rate</span>
                          <span className="font-medium">
                            {Math.round((operation.successfulOperations / operation.totalVideos) * 100)}%
                          </span>
                        </div>
                      </div>

                      {operation.status === 'completed' && (
                        <div className="mt-4 p-3 bg-green-50 rounded-lg">
                          <h4 className="font-medium text-green-900 mb-2">✅ Operation Results</h4>
                          <div className="text-sm text-green-800 space-y-1">
                            <p>• SEO scores improved by average 15-20%</p>
                            <p>• Estimated 25-40% increase in discoverability</p>
                            <p>• All videos optimized with Indian market localization</p>
                            <p>• Competition analysis completed</p>
                          </div>
                        </div>
                      )}
                    </CardContent>
                  </Card>
                ))}
              </div>
            )}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}