'use client'

import React, { useState } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import {
  Plus,
  Search,
  MoreVertical,
  PlayCircle,
  Eye,
  Clock,
  Users,
  Edit,
  Trash2,
  Share2,
  TrendingUp
} from 'lucide-react'

const playlists = [
  {
    id: 1,
    title: "Complete YouTube SEO Course",
    thumbnail: "/api/placeholder/300/200",
    videoCount: 12,
    totalViews: "450K",
    totalDuration: "2h 15m",
    status: "published",
    lastUpdated: "2 days ago",
    description: "Everything you need to know about YouTube SEO optimization"
  },
  {
    id: 2,
    title: "Video Editing Masterclass",
    thumbnail: "/api/placeholder/300/200",
    videoCount: 8,
    totalViews: "280K",
    totalDuration: "1h 45m",
    status: "published",
    lastUpdated: "1 week ago",
    description: "Professional video editing techniques and tips"
  },
  {
    id: 3,
    title: "Content Creator Tips",
    thumbnail: "/api/placeholder/300/200",
    videoCount: 15,
    totalViews: "320K",
    totalDuration: "3h 20m",
    status: "draft",
    lastUpdated: "3 days ago",
    description: "Essential tips for growing your content creation business"
  },
  {
    id: 4,
    title: "Behind the Scenes",
    thumbnail: "/api/placeholder/300/200",
    videoCount: 6,
    totalViews: "150K",
    totalDuration: "45m",
    status: "published",
    lastUpdated: "5 days ago",
    description: "Behind the scenes content and vlogs"
  }
]

const recentVideos = [
  {
    id: 1,
    title: "How to Create Engaging Thumbnails",
    thumbnail: "/api/placeholder/120/68",
    views: "89K",
    duration: "8:45",
    playlist: "YouTube SEO Course"
  },
  {
    id: 2,
    title: "Keyword Research for YouTube",
    thumbnail: "/api/placeholder/120/68",
    views: "67K",
    duration: "12:30",
    playlist: "YouTube SEO Course"
  },
  {
    id: 3,
    title: "Advanced Color Grading Tips",
    thumbnail: "/api/placeholder/120/68",
    views: "45K",
    duration: "15:20",
    playlist: "Video Editing Masterclass"
  }
]

export default function PlaylistsPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [selectedTab, setSelectedTab] = useState('all')

  const filteredPlaylists = playlists.filter(playlist =>
    playlist.title.toLowerCase().includes(searchTerm.toLowerCase())
  )

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Playlists</h1>
              <p className="text-gray-600">Organize your videos into collections</p>
            </div>
            <Button>
              <Plus className="w-4 h-4 mr-2" />
              Create Playlist
            </Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Search and Filter */}
        <div className="flex flex-col sm:flex-row gap-4 mb-8">
          <div className="relative flex-1">
            <Search className="absolute left-3 top-3 h-4 w-4 text-gray-400" />
            <Input
              placeholder="Search playlists..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="pl-10"
            />
          </div>
          <div className="flex gap-2">
            <Button variant="outline">All Status</Button>
            <Button variant="outline">Sort by Date</Button>
          </div>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Total Playlists</p>
                  <p className="text-3xl font-bold text-gray-900">24</p>
                </div>
                <div className="bg-blue-50 p-3 rounded-full">
                  <PlayCircle className="w-6 h-6 text-blue-600" />
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Total Videos</p>
                  <p className="text-3xl font-bold text-gray-900">186</p>
                </div>
                <div className="bg-green-50 p-3 rounded-full">
                  <Eye className="w-6 h-6 text-green-600" />
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Watch Time</p>
                  <p className="text-3xl font-bold text-gray-900">24.5h</p>
                </div>
                <div className="bg-purple-50 p-3 rounded-full">
                  <Clock className="w-6 h-6 text-purple-600" />
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Avg. Views</p>
                  <p className="text-3xl font-bold text-gray-900">67K</p>
                </div>
                <div className="bg-orange-50 p-3 rounded-full">
                  <TrendingUp className="w-6 h-6 text-orange-600" />
                </div>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Main Content */}
        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="mb-6">
            <TabsTrigger value="all">All Playlists</TabsTrigger>
            <TabsTrigger value="published">Published</TabsTrigger>
            <TabsTrigger value="draft">Drafts</TabsTrigger>
            <TabsTrigger value="recent">Recent Videos</TabsTrigger>
          </TabsList>

          <TabsContent value="all" className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredPlaylists.map((playlist) => (
                <Card key={playlist.id} className="hover:shadow-lg transition-shadow">
                  <div className="relative">
                    <div className="w-full h-48 bg-gray-200 rounded-t-lg flex items-center justify-center">
                      <PlayCircle className="w-16 h-16 text-gray-400" />
                    </div>
                    <div className="absolute top-3 right-3">
                      <Button size="sm" variant="secondary" className="h-8 w-8 p-0">
                        <MoreVertical className="w-4 h-4" />
                      </Button>
                    </div>
                    <Badge
                      className={`absolute bottom-3 left-3 ${
                        playlist.status === 'published'
                          ? 'bg-green-500'
                          : 'bg-yellow-500'
                      }`}
                    >
                      {playlist.status}
                    </Badge>
                  </div>

                  <CardContent className="p-6">
                    <h3 className="font-semibold text-lg mb-2 line-clamp-2">
                      {playlist.title}
                    </h3>
                    <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                      {playlist.description}
                    </p>

                    <div className="space-y-2 text-sm text-gray-500 mb-4">
                      <div className="flex items-center justify-between">
                        <span>{playlist.videoCount} videos</span>
                        <span>{playlist.totalViews} views</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span>{playlist.totalDuration}</span>
                        <span>{playlist.lastUpdated}</span>
                      </div>
                    </div>

                    <div className="flex gap-2">
                      <Button size="sm" className="flex-1">
                        <Edit className="w-4 h-4 mr-2" />
                        Edit
                      </Button>
                      <Button size="sm" variant="outline">
                        <Share2 className="w-4 h-4" />
                      </Button>
                      <Button size="sm" variant="outline">
                        <Trash2 className="w-4 h-4" />
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          <TabsContent value="published">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredPlaylists
                .filter(p => p.status === 'published')
                .map((playlist) => (
                  <Card key={playlist.id} className="hover:shadow-lg transition-shadow">
                    <div className="relative">
                      <div className="w-full h-48 bg-gray-200 rounded-t-lg flex items-center justify-center">
                        <PlayCircle className="w-16 h-16 text-gray-400" />
                      </div>
                      <Badge className="absolute bottom-3 left-3 bg-green-500">
                        Published
                      </Badge>
                    </div>

                    <CardContent className="p-6">
                      <h3 className="font-semibold text-lg mb-2">{playlist.title}</h3>
                      <p className="text-gray-600 text-sm mb-4">{playlist.description}</p>

                      <div className="space-y-2 text-sm text-gray-500 mb-4">
                        <div className="flex items-center justify-between">
                          <span>{playlist.videoCount} videos</span>
                          <span>{playlist.totalViews} views</span>
                        </div>
                      </div>

                      <Button size="sm" className="w-full">
                        View Playlist
                      </Button>
                    </CardContent>
                  </Card>
                ))}
            </div>
          </TabsContent>

          <TabsContent value="draft">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredPlaylists
                .filter(p => p.status === 'draft')
                .map((playlist) => (
                  <Card key={playlist.id} className="hover:shadow-lg transition-shadow">
                    <div className="relative">
                      <div className="w-full h-48 bg-gray-200 rounded-t-lg flex items-center justify-center">
                        <PlayCircle className="w-16 h-16 text-gray-400" />
                      </div>
                      <Badge className="absolute bottom-3 left-3 bg-yellow-500">
                        Draft
                      </Badge>
                    </div>

                    <CardContent className="p-6">
                      <h3 className="font-semibold text-lg mb-2">{playlist.title}</h3>
                      <p className="text-gray-600 text-sm mb-4">{playlist.description}</p>

                      <div className="space-y-2 text-sm text-gray-500 mb-4">
                        <span>{playlist.videoCount} videos</span>
                      </div>

                      <Button size="sm" className="w-full">
                        Continue Editing
                      </Button>
                    </CardContent>
                  </Card>
                ))}
            </div>
          </TabsContent>

          <TabsContent value="recent">
            <Card>
              <CardHeader>
                <CardTitle>Recent Videos</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {recentVideos.map((video) => (
                    <div key={video.id} className="flex items-center space-x-4 p-4 border rounded-lg hover:bg-gray-50">
                      <div className="relative">
                        <div className="w-24 h-14 bg-gray-200 rounded flex items-center justify-center">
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
                          {video.views} views • In "{video.playlist}"
                        </div>
                      </div>
                      <Button size="sm" variant="outline">
                        Manage
                      </Button>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  )
}