'use client';

import { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Button } from './ui/button';
import { Progress } from './ui/progress';

interface OperationStats {
  totalOperations: number;
  completedOperations: number;
  activeOperations: number;
  failedOperations: number;
  totalVideosProcessed: number;
  averageSuccessRate: number;
  averageSEOImprovement: number;
  estimatedViewsIncrease: string;
}

interface RecentOperation {
  id: string;
  type: string;
  status: 'completed' | 'processing' | 'failed';
  videosProcessed: number;
  successRate: number;
  completedAt: string;
  results?: {
    seoScoreImprovement?: number;
    playlistsCreated?: number;
    averageEngagement?: number;
  };
}

const mockStats: OperationStats = {
  totalOperations: 28,
  completedOperations: 24,
  activeOperations: 2,
  failedOperations: 2,
  totalVideosProcessed: 156,
  averageSuccessRate: 92,
  averageSEOImprovement: 18,
  estimatedViewsIncrease: '35-50%'
};

const mockRecentOperations: RecentOperation[] = [
  {
    id: 'op_001',
    type: 'bulk_seo',
    status: 'completed',
    videosProcessed: 15,
    successRate: 94,
    completedAt: '2 hours ago',
    results: {
      seoScoreImprovement: 22,
      averageEngagement: 15
    }
  },
  {
    id: 'op_002',
    type: 'playlist_creation',
    status: 'processing',
    videosProcessed: 8,
    successRate: 100,
    completedAt: 'In progress',
    results: {
      playlistsCreated: 3
    }
  },
  {
    id: 'op_003',
    type: 'ab_testing',
    status: 'completed',
    videosProcessed: 24,
    successRate: 89,
    completedAt: '1 day ago',
    results: {
      averageEngagement: 12
    }
  },
  {
    id: 'op_004',
    type: 'thumbnail_generation',
    status: 'failed',
    videosProcessed: 5,
    successRate: 20,
    completedAt: '2 days ago'
  }
];

export default function BulkOperationsDashboard() {
  const [stats, setStats] = useState<OperationStats>(mockStats);
  const [recentOperations, setRecentOperations] = useState<RecentOperation[]>(mockRecentOperations);
  const [isLoading, setIsLoading] = useState(false);

  const getOperationIcon = (type: string) => {
    const icons: { [key: string]: string } = {
      'bulk_seo': '🔍',
      'playlist_creation': '📋',
      'ab_testing': '🧪',
      'thumbnail_generation': '🖼️',
      'title_optimization': '📝',
      'description_update': '📄',
      'tag_optimization': '🏷️',
      'translation': '🌐'
    };
    return icons[type] || '⚙️';
  };

  const getOperationName = (type: string) => {
    const names: { [key: string]: string } = {
      'bulk_seo': 'Bulk SEO Optimization',
      'playlist_creation': 'Playlist Creation',
      'ab_testing': 'A/B Testing',
      'thumbnail_generation': 'Thumbnail Generation',
      'title_optimization': 'Title Optimization',
      'description_update': 'Description Update',
      'tag_optimization': 'Tag Optimization',
      'translation': 'Multi-language Translation'
    };
    return names[type] || 'Unknown Operation';
  };

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: string } = {
      'completed': 'bg-green-100 text-green-800',
      'processing': 'bg-blue-100 text-blue-800',
      'failed': 'bg-red-100 text-red-800'
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  const refreshData = async () => {
    setIsLoading(true);
    // Simulate API call
    setTimeout(() => {
      setIsLoading(false);
    }, 1000);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Operations Dashboard</h2>
          <p className="text-gray-600">Monitor and analyze your bulk operations performance</p>
        </div>
        <Button 
          variant="outline" 
          onClick={refreshData}
          disabled={isLoading}
          className="flex items-center space-x-2"
        >
          {isLoading ? (
            <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-gray-600"></div>
          ) : (
            <span>🔄</span>
          )}
          <span>Refresh</span>
        </Button>
      </div>

      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <CardContent className="p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                  <span className="text-blue-600 text-xl">⚡</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Operations</p>
                <p className="text-2xl font-semibold text-gray-900">{stats.totalOperations}</p>
                <p className="text-xs text-green-600">↗ +3 this week</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
                  <span className="text-green-600 text-xl">📊</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Success Rate</p>
                <p className="text-2xl font-semibold text-gray-900">{stats.averageSuccessRate}%</p>
                <p className="text-xs text-green-600">↗ +2% improvement</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
                  <span className="text-purple-600 text-xl">📺</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Videos Processed</p>
                <p className="text-2xl font-semibold text-gray-900">{stats.totalVideosProcessed}</p>
                <p className="text-xs text-blue-600">+24 today</p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardContent className="p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-yellow-100 rounded-lg flex items-center justify-center">
                  <span className="text-yellow-600 text-xl">📈</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">SEO Improvement</p>
                <p className="text-2xl font-semibold text-gray-900">+{stats.averageSEOImprovement}%</p>
                <p className="text-xs text-green-600">Avg score boost</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Recent Operations */}
        <div className="lg:col-span-2">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <span>📋</span>
                <span>Recent Operations</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {recentOperations.map((operation) => (
                  <div key={operation.id} className="flex items-center justify-between p-4 border rounded-lg">
                    <div className="flex items-center space-x-4">
                      <div className="text-2xl">
                        {getOperationIcon(operation.type)}
                      </div>
                      <div>
                        <h4 className="font-medium text-gray-900">
                          {getOperationName(operation.type)}
                        </h4>
                        <div className="flex items-center space-x-2 mt-1">
                          <Badge className={getStatusColor(operation.status)}>
                            {operation.status.toUpperCase()}
                          </Badge>
                          <span className="text-sm text-gray-600">
                            {operation.videosProcessed} videos • {operation.successRate}% success
                          </span>
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      <p className="text-sm text-gray-600">{operation.completedAt}</p>
                      {operation.results && (
                        <div className="text-xs text-green-600 mt-1">
                          {operation.results.seoScoreImprovement && 
                            `+${operation.results.seoScoreImprovement}% SEO`
                          }
                          {operation.results.playlistsCreated && 
                            `${operation.results.playlistsCreated} playlists`
                          }
                          {operation.results.averageEngagement && 
                            `+${operation.results.averageEngagement}% engagement`
                          }
                        </div>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Performance Insights */}
        <div>
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <span>💡</span>
                <span>Performance Insights</span>
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="p-4 bg-green-50 rounded-lg">
                <div className="flex items-center space-x-2 mb-2">
                  <span className="text-green-600">📈</span>
                  <span className="font-medium text-green-900">Views Increase</span>
                </div>
                <p className="text-2xl font-bold text-green-900">{stats.estimatedViewsIncrease}</p>
                <p className="text-sm text-green-700">From optimized videos</p>
              </div>

              <div className="p-4 bg-blue-50 rounded-lg">
                <div className="flex items-center space-x-2 mb-2">
                  <span className="text-blue-600">🎯</span>
                  <span className="font-medium text-blue-900">Best Performing</span>
                </div>
                <p className="text-lg font-semibold text-blue-900">SEO Optimization</p>
                <p className="text-sm text-blue-700">94% average success rate</p>
              </div>

              <div className="p-4 bg-purple-50 rounded-lg">
                <div className="flex items-center space-x-2 mb-2">
                  <span className="text-purple-600">🚀</span>
                  <span className="font-medium text-purple-900">Next Suggestion</span>
                </div>
                <p className="text-sm text-purple-900 font-medium mb-1">Playlist Creation</p>
                <p className="text-xs text-purple-700">
                  Your videos would benefit from organized playlists for better discoverability
                </p>
              </div>

              <div className="space-y-2">
                <h4 className="font-medium text-gray-900">Operation Health</h4>
                <div className="space-y-2">
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">SEO Operations</span>
                    <span className="text-green-600 font-medium">Excellent</span>
                  </div>
                  <Progress value={94} className="h-1.5" />
                  
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">Playlist Operations</span>
                    <span className="text-blue-600 font-medium">Good</span>
                  </div>
                  <Progress value={87} className="h-1.5" />
                  
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">A/B Testing</span>
                    <span className="text-yellow-600 font-medium">Average</span>
                  </div>
                  <Progress value={73} className="h-1.5" />
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>

      {/* Quick Actions */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <span>⚡</span>
            <span>Quick Actions</span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <Button variant="outline" className="h-20 flex-col space-y-2">
              <span className="text-2xl">🔍</span>
              <span className="text-sm">Bulk SEO</span>
            </Button>
            <Button variant="outline" className="h-20 flex-col space-y-2">
              <span className="text-2xl">📋</span>
              <span className="text-sm">Create Playlist</span>
            </Button>
            <Button variant="outline" className="h-20 flex-col space-y-2">
              <span className="text-2xl">🧪</span>
              <span className="text-sm">A/B Test</span>
            </Button>
            <Button variant="outline" className="h-20 flex-col space-y-2">
              <span className="text-2xl">📊</span>
              <span className="text-sm">Analytics</span>
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}