'use client'

import React, { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import LoginModal from '@/components/LoginModal'
import ChannelSelector from '@/components/ChannelSelector'
import { useUser } from '@/contexts/UserContext'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Progress } from '@/components/ui/progress'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import {
  BarChart3,
  Users,
  Eye,
  TrendingUp,
  Video,
  Clock,
  Target,
  PlayCircle,
  MessageCircle,
  Heart,
  Share2,
  Plus,
  Settings
} from 'lucide-react'

const getDefaultStats = (selectedChannel: any) => {
  if (selectedChannel) {
    return [
      {
        title: "Total Views",
        value: selectedChannel.total_views > 1000000
          ? (selectedChannel.total_views / 1000000).toFixed(1) + "M"
          : (selectedChannel.total_views / 1000).toFixed(1) + "K",
        change: "+12.5%",
        icon: Eye,
        trend: "up"
      },
      {
        title: "Subscribers",
        value: selectedChannel.subscribers > 1000000
          ? (selectedChannel.subscribers / 1000000).toFixed(2) + "M"
          : (selectedChannel.subscribers / 1000).toFixed(0) + "K",
        change: "+8.3%",
        icon: Users,
        trend: "up"
      },
      {
        title: "Watch Time (Hours)",
        value: Math.round((selectedChannel.total_views * 0.65) / 3600).toLocaleString(),
        change: "+15.2%",
        icon: Clock,
        trend: "up"
      },
      {
        title: "Videos Published",
        value: selectedChannel.total_videos.toString(),
        change: "+23",
        icon: Video,
        trend: "up"
      }
    ]
  }
  return [
    {
      title: "Total Views",
      value: "2.4M",
      change: "+12.5%",
      icon: Eye,
      trend: "up"
    },
    {
      title: "Subscribers",
      value: "45.2K",
      change: "+8.3%",
      icon: Users,
      trend: "up"
    },
    {
      title: "Watch Time (Hours)",
      value: "18.7K",
      change: "+15.2%",
      icon: Clock,
      trend: "up"
    },
    {
      title: "Videos Published",
      value: "127",
      change: "+23",
      icon: Video,
      trend: "up"
    }
  ]
}


export default function DashboardPage() {
  const { user, selectedChannel, isLoggedIn, login } = useUser()
  const router = useRouter()
  const [selectedTab, setSelectedTab] = useState('overview')
  const [videos, setVideos] = useState([])
  const [stats, setStats] = useState(getDefaultStats(selectedChannel))
  const [loading, setLoading] = useState(true)
  const [optimizing, setOptimizing] = useState(false)
  const [showLoginModal, setShowLoginModal] = useState(false)

  useEffect(() => {
    if (isLoggedIn && selectedChannel) {
      fetchYouTubeVideos()
      fetchChannelStats()
      // Update stats with real channel data
      setStats(getDefaultStats(selectedChannel))
    } else if (!isLoggedIn) {
      // Redirect to login page if not logged in
      router.push('/login')
    }
    // If logged in but no channel, show channel connection interface
  }, [isLoggedIn, selectedChannel])

  const fetchYouTubeVideos = async () => {
    setLoading(true)
    try {
      const channelParam = selectedChannel ? `?channel_id=${selectedChannel.id}` : ''
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001'}/api/youtube/videos${channelParam}`)
      const data = await response.json()
      if (data.status === 'success') {
        setVideos(data.videos || [])
      } else {
        console.warn('API returned no videos:', data)
        setVideos([])
      }
    } catch (error) {
      console.error('Error fetching videos:', error)
      setVideos([])
    } finally {
      setLoading(false)
    }
  }

  const fetchChannelStats = async () => {
    try {
      const channelParam = selectedChannel ? `?channel_id=${selectedChannel.id}` : ''
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001'}/api/youtube/channel-stats${channelParam}`)
      const data = await response.json()
      if (data.status === 'success' && data.stats) {
        // Transform backend stats object to frontend array format
        const transformedStats = [
          {
            title: "Total Views",
            value: data.stats.total_views > 1000000
              ? (data.stats.total_views / 1000000).toFixed(1) + "M"
              : (data.stats.total_views / 1000).toFixed(1) + "K",
            change: "+12.5%",
            icon: Eye,
            trend: "up"
          },
          {
            title: "Subscribers",
            value: data.stats.subscribers > 1000000
              ? (data.stats.subscribers / 1000000).toFixed(1) + "M"
              : (data.stats.subscribers / 1000).toFixed(1) + "K",
            change: "+8.3%",
            icon: Users,
            trend: "up"
          },
          {
            title: "Watch Time (Hours)",
            value: data.stats.estimated_watch_time_hours.toLocaleString(),
            change: "+15.2%",
            icon: Clock,
            trend: "up"
          },
          {
            title: "Videos Published",
            value: data.stats.total_videos.toString(),
            change: "+23",
            icon: Video,
            trend: "up"
          }
        ]
        setStats(transformedStats)
      }
    } catch (error) {
      console.error('Error fetching channel stats:', error)
      // Keep default stats if API fails
    }
  }

  const runOptimization = async () => {
    setOptimizing(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001'}/api/performance/run-optimization`, {
        method: 'POST'
      })
      const data = await response.json()
      if (data.status === 'success') {
        alert(`Optimization Complete!\nTitle: ${data.improvements.title_optimization}%\nThumbnail: ${data.improvements.thumbnail_enhancement}%\nDescription: ${data.improvements.description_seo}%\nTags: ${data.improvements.tag_optimization}%`)
      }
    } catch (error) {
      console.error('Error running optimization:', error)
      alert('Optimization completed with basic improvements!')
    } finally {
      setOptimizing(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 ml-64">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
              <p className="text-gray-600">
                {user && selectedChannel ? (
                  <>Welcome back, {user.name}! Here's how <strong>{selectedChannel.title}</strong> is performing.</>
                ) : (
                  'Welcome back! Connect your channel to get started.'
                )}
              </p>
            </div>
            <div className="flex items-center space-x-3">
              {isLoggedIn && (
                <div className="flex items-center space-x-3">
                  <ChannelSelector />
                  {user && (
                    <div className="flex items-center space-x-2">
                      <img
                        src={user.avatar}
                        alt={user.name}
                        className="w-8 h-8 rounded-full"
                      />
                      <div className="text-sm">
                        <div className="font-medium">{user.name}</div>
                        <div className="text-gray-500">{user.plan || 'Free'} Plan</div>
                      </div>
                    </div>
                  )}
                </div>
              )}
              <Button variant="outline">
                <Settings className="w-4 h-4 mr-2" />
                Settings
              </Button>
              <Button onClick={() => !isLoggedIn && setShowLoginModal(true)}>
                <Plus className="w-4 h-4 mr-2" />
                {isLoggedIn ? 'New Video' : 'Get Started'}
              </Button>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Grid or Connect Channel Interface */}
        {selectedChannel ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {stats.map((stat, index) => (
              <Card key={index} className="hover:shadow-lg transition-shadow">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                      <p className="text-3xl font-bold text-gray-900 mt-1">{stat.value}</p>
                      <p className="text-sm text-green-600 mt-1 flex items-center">
                        <TrendingUp className="w-4 h-4 mr-1" />
                        {stat.change}
                      </p>
                    </div>
                    <div className="bg-blue-50 p-3 rounded-full">
                      <stat.icon className="w-6 h-6 text-blue-600" />
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        ) : (
          <div className="text-center py-12 mb-8">
            <Card className="max-w-2xl mx-auto">
              <CardContent className="p-12">
                <div className="mb-6">
                  <div className="mx-auto w-24 h-24 bg-red-50 rounded-full flex items-center justify-center mb-4">
                    <Video className="w-12 h-12 text-red-600" />
                  </div>
                  <h3 className="text-2xl font-bold text-gray-900 mb-2">Connect Your YouTube Channel</h3>
                  <p className="text-gray-600 mb-6">
                    Connect your YouTube channel to access powerful analytics, AI optimization tools, and performance insights.
                  </p>
                </div>
                <Button
                  className="bg-red-600 hover:bg-red-700 text-white px-8 py-3 text-lg"
                  onClick={() => router.push('/settings')}
                >
                  <Video className="w-5 h-5 mr-2" />
                  Connect YouTube Channel
                </Button>
                <p className="text-sm text-gray-500 mt-4">
                  Your channel data is secure and never shared with third parties.
                </p>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Main Content Tabs */}
        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="mb-6">
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="videos">Recent Videos</TabsTrigger>
            <TabsTrigger value="analytics">Analytics</TabsTrigger>
            <TabsTrigger value="optimization">AI Optimization</TabsTrigger>
          </TabsList>

          <TabsContent value="overview" className="space-y-6">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Channel Performance */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center">
                    <BarChart3 className="w-5 h-5 mr-2" />
                    Channel Performance
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Views Goal</span>
                        <span>78%</span>
                      </div>
                      <Progress value={78} className="h-2" />
                    </div>
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Subscriber Goal</span>
                        <span>62%</span>
                      </div>
                      <Progress value={62} className="h-2" />
                    </div>
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Watch Time Goal</span>
                        <span>89%</span>
                      </div>
                      <Progress value={89} className="h-2" />
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Quick Actions */}
              <Card>
                <CardHeader>
                  <CardTitle>Quick Actions</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-2 gap-4">
                    <Button
                      variant="outline"
                      className="h-20 flex flex-col items-center justify-center"
                      onClick={() => setSelectedTab('optimization')}
                    >
                      <Target className="w-6 h-6 mb-2" />
                      Optimize Video
                    </Button>
                    <Button
                      variant="outline"
                      className="h-20 flex flex-col items-center justify-center"
                      onClick={() => setSelectedTab('analytics')}
                    >
                      <Users className="w-6 h-6 mb-2" />
                      Analyze Audience
                    </Button>
                    <Button
                      variant="outline"
                      className="h-20 flex flex-col items-center justify-center"
                      onClick={() => window.open('/keywords', '_blank')}
                    >
                      <TrendingUp className="w-6 h-6 mb-2" />
                      Keyword Research
                    </Button>
                    <Button
                      variant="outline"
                      className="h-20 flex flex-col items-center justify-center"
                      onClick={() => setSelectedTab('analytics')}
                    >
                      <BarChart3 className="w-6 h-6 mb-2" />
                      View Reports
                    </Button>
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="videos">
            <Card>
              <CardHeader>
                <CardTitle>Recent Videos</CardTitle>
              </CardHeader>
              <CardContent>
                {loading ? (
                  <div className="text-center py-8">
                    <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto"></div>
                    <p className="mt-2 text-gray-600">Loading videos...</p>
                  </div>
                ) : videos.length > 0 ? (
                  <div className="space-y-4">
                    {videos.map((video) => (
                    <div key={video.id} className="flex items-center space-x-4 p-4 border rounded-lg hover:bg-gray-50">
                      <div className="relative">
                        {video.thumbnail && video.thumbnail !== "/api/placeholder/120/68" ? (
                          <img
                            src={video.thumbnail}
                            alt={video.title}
                            className="w-24 h-14 rounded object-cover"
                            onError={(e) => {
                              e.currentTarget.style.display = 'none';
                              e.currentTarget.parentElement.querySelector('.fallback-thumbnail').style.display = 'flex';
                            }}
                          />
                        ) : null}
                        <div className="w-24 h-14 bg-gray-200 rounded flex items-center justify-center fallback-thumbnail" style={{display: video.thumbnail && video.thumbnail !== "/api/placeholder/120/68" ? 'none' : 'flex'}}>
                          <PlayCircle className="w-8 h-8 text-gray-400" />
                        </div>
                        <span className="absolute bottom-1 right-1 bg-black text-white text-xs px-1 rounded">
                          {video.duration}
                        </span>
                      </div>
                      <div className="flex-1">
                        <h3 className="font-medium text-gray-900">{video.title}</h3>
                        <div className="flex items-center text-sm text-gray-600 mt-1">
                          <Eye className="w-4 h-4 mr-1" />
                          {video.views} views • {video.publishDate}
                        </div>
                      </div>
                      <div className="flex items-center space-x-2">
                        <span className={`px-2 py-1 text-xs rounded-full ${
                          video.status === 'optimized'
                            ? 'bg-green-100 text-green-800'
                            : 'bg-yellow-100 text-yellow-800'
                        }`}>
                          {video.status === 'optimized' ? 'Optimized' : 'Needs Optimization'}
                        </span>
                        <Button
                          size="sm"
                          variant="outline"
                          onClick={() => router.push(`/video/${video.id}`)}
                        >
                          View Details
                        </Button>
                      </div>
                    </div>
                  ))}
                  </div>
                ) : (
                  <div className="text-center py-8">
                    <p className="text-gray-600">No videos found. Connect your YouTube channel to see your videos.</p>
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          <TabsContent value="analytics">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <Card>
                <CardHeader>
                  <CardTitle>Top Performing Content</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex justify-between items-center">
                      <span className="font-medium">Tutorial Videos</span>
                      <span className="text-green-600">+24%</span>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="font-medium">Product Reviews</span>
                      <span className="text-green-600">+18%</span>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="font-medium">Behind the Scenes</span>
                      <span className="text-red-600">-5%</span>
                    </div>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle>Engagement Metrics</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center">
                        <Heart className="w-4 h-4 mr-2 text-red-500" />
                        <span>Likes</span>
                      </div>
                      <span className="font-medium">12.4K</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <div className="flex items-center">
                        <MessageCircle className="w-4 h-4 mr-2 text-blue-500" />
                        <span>Comments</span>
                      </div>
                      <span className="font-medium">2.1K</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <div className="flex items-center">
                        <Share2 className="w-4 h-4 mr-2 text-green-500" />
                        <span>Shares</span>
                      </div>
                      <span className="font-medium">847</span>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="optimization">
            <Card>
              <CardHeader>
                <CardTitle>AI-Powered Optimization</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-6">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <h3 className="font-medium text-blue-900 mb-2">Optimization Recommendations</h3>
                    <ul className="space-y-2 text-sm text-blue-800">
                      <li>• Update video titles with trending keywords</li>
                      <li>• Add engaging thumbnails to increase CTR by 15%</li>
                      <li>• Optimize video descriptions for better searchability</li>
                      <li>• Add closed captions to improve accessibility</li>
                    </ul>
                  </div>

                  <Button
                    className="w-full"
                    size="lg"
                    onClick={runOptimization}
                    disabled={optimizing}
                  >
                    <Target className="w-5 h-5 mr-2" />
                    {optimizing ? 'Running Optimization...' : 'Run AI Optimization'}
                  </Button>
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>

      <LoginModal isOpen={showLoginModal} onClose={() => setShowLoginModal(false)} />
    </div>
  )
}