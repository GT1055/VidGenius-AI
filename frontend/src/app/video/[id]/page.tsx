'use client'

import { useState, useEffect } from 'react'
import { useParams, useRouter } from 'next/navigation'
import { ArrowLeft, Eye, ThumbsUp, MessageCircle, Clock, TrendingUp, AlertTriangle, CheckCircle, Star, Zap } from 'lucide-react'

interface VideoDetails {
  id: string
  title: string
  description: string
  views: string
  likes: number
  comments: number
  duration: string
  publishDate: string
  thumbnail: string
  status: string
}

interface SEOAnalysis {
  title_analysis: {
    score: number
    word_count: number
    char_count: number
    issues: string[]
    suggestions: string[]
  }
  description_analysis: {
    score: number
    char_count: number
    word_count: number
    issues: string[]
    suggestions: string[]
  }
  tags_analysis: {
    score: number
    tag_count: number
    avg_tag_length: number
    issues: string[]
    suggestions: string[]
  }
  performance_metrics: {
    views: number
    likes: number
    comments: number
    engagement_rate: number
  }
  optimization_suggestions: string[]
}

export default function VideoAnalysisPage() {
  const params = useParams()
  const router = useRouter()
  const videoId = params.id as string

  const [video, setVideo] = useState<VideoDetails | null>(null)
  const [seoAnalysis, setSeoAnalysis] = useState<SEOAnalysis | null>(null)
  const [loading, setLoading] = useState(true)
  const [activeTab, setActiveTab] = useState('overview')

  useEffect(() => {
    fetchVideoDetails()
    fetchSEOAnalysis()
  }, [videoId])

  const fetchVideoDetails = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/youtube/videos`)
      const data = await response.json()

      if (data.status === 'success') {
        const foundVideo = data.videos.find((v: VideoDetails) => v.id === videoId)
        if (foundVideo) {
          setVideo(foundVideo)
        }
      }
    } catch (error) {
      console.error('Error fetching video details:', error)
    }
  }

  const fetchSEOAnalysis = async () => {
    try {
      // Mock SEO analysis data for now - would connect to real YouTube Data API
      const mockAnalysis: SEOAnalysis = {
        title_analysis: {
          score: 85,
          word_count: 8,
          char_count: 47,
          issues: [],
          suggestions: ['Consider adding emotional triggers like "Amazing" or "Ultimate"']
        },
        description_analysis: {
          score: 72,
          char_count: 156,
          word_count: 28,
          issues: ['Description could be longer for better SEO'],
          suggestions: ['Add more detail (aim for 250+ characters)', 'Include relevant keywords', 'Add timestamps for better user experience']
        },
        tags_analysis: {
          score: 68,
          tag_count: 6,
          avg_tag_length: 12.5,
          issues: ['Could use more specific tags'],
          suggestions: ['Add 2-3 more relevant tags', 'Use longer, more specific tags']
        },
        performance_metrics: {
          views: 125000,
          likes: 2543,
          comments: 87,
          engagement_rate: 2.1
        },
        optimization_suggestions: [
          'Add timestamps to description for better user engagement',
          'Include call-to-action in description (subscribe, like, comment)',
          'Use trending keywords in title and description',
          'Create eye-catching thumbnail with bright colors',
          'Add end screens to promote other videos'
        ]
      }
      setSeoAnalysis(mockAnalysis)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching SEO analysis:', error)
      setLoading(false)
    }
  }

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-green-600'
    if (score >= 60) return 'text-yellow-600'
    return 'text-red-600'
  }

  const getScoreBg = (score: number) => {
    if (score >= 80) return 'bg-green-100'
    if (score >= 60) return 'bg-yellow-100'
    return 'bg-red-100'
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Analyzing video...</p>
        </div>
      </div>
    )
  }

  if (!video) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-gray-900 mb-4">Video Not Found</h1>
          <button
            onClick={() => router.back()}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
          >
            Go Back
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 ml-64">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between py-4">
            <div className="flex items-center space-x-4">
              <button
                onClick={() => router.back()}
                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
              >
                <ArrowLeft className="h-5 w-5 text-gray-600" />
              </button>
              <h1 className="text-xl font-semibold text-gray-900">Video Analysis</h1>
            </div>
            <div className="flex items-center space-x-2">
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                video.status === 'optimized' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
              }`}>
                {video.status === 'optimized' ? 'Optimized' : 'Needs Optimization'}
              </span>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Video Overview */}
        <div className="bg-white rounded-lg shadow-sm border p-6 mb-8">
          <div className="flex flex-col lg:flex-row gap-6">
            <div className="lg:w-1/3">
              <img
                src={video.thumbnail}
                alt={video.title}
                className="w-full aspect-video object-cover rounded-lg"
              />
            </div>
            <div className="lg:w-2/3">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">{video.title}</h2>
              <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-4">
                <div className="flex items-center space-x-2">
                  <Eye className="h-4 w-4 text-gray-500" />
                  <span className="text-sm text-gray-600">{video.views} views</span>
                </div>
                <div className="flex items-center space-x-2">
                  <ThumbsUp className="h-4 w-4 text-gray-500" />
                  <span className="text-sm text-gray-600">{video.likes.toLocaleString()} likes</span>
                </div>
                <div className="flex items-center space-x-2">
                  <MessageCircle className="h-4 w-4 text-gray-500" />
                  <span className="text-sm text-gray-600">{video.comments} comments</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Clock className="h-4 w-4 text-gray-500" />
                  <span className="text-sm text-gray-600">{video.duration}</span>
                </div>
              </div>
              <p className="text-gray-600 text-sm">{video.description}</p>
              <p className="text-gray-500 text-xs mt-2">Published {video.publishDate}</p>
            </div>
          </div>
        </div>

        {/* Tabs */}
        <div className="bg-white rounded-lg shadow-sm border">
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8 px-6">
              {[
                { id: 'overview', name: 'Overview', icon: TrendingUp },
                { id: 'seo', name: 'SEO Analysis', icon: Star },
                { id: 'optimization', name: 'Optimization', icon: Zap }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center space-x-2 py-4 px-1 border-b-2 font-medium text-sm ${
                    activeTab === tab.id
                      ? 'border-blue-500 text-blue-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  <tab.icon className="h-4 w-4" />
                  <span>{tab.name}</span>
                </button>
              ))}
            </nav>
          </div>

          <div className="p-6">
            {activeTab === 'overview' && seoAnalysis && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">Performance Overview</h3>

                {/* Performance Metrics */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-sm font-medium text-blue-600">Engagement Rate</p>
                        <p className="text-2xl font-bold text-blue-900">{seoAnalysis.performance_metrics.engagement_rate}%</p>
                      </div>
                      <TrendingUp className="h-8 w-8 text-blue-600" />
                    </div>
                  </div>

                  <div className="bg-green-50 p-4 rounded-lg">
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-sm font-medium text-green-600">Total Views</p>
                        <p className="text-2xl font-bold text-green-900">{seoAnalysis.performance_metrics.views.toLocaleString()}</p>
                      </div>
                      <Eye className="h-8 w-8 text-green-600" />
                    </div>
                  </div>

                  <div className="bg-purple-50 p-4 rounded-lg">
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-sm font-medium text-purple-600">Interactions</p>
                        <p className="text-2xl font-bold text-purple-900">{(seoAnalysis.performance_metrics.likes + seoAnalysis.performance_metrics.comments).toLocaleString()}</p>
                      </div>
                      <MessageCircle className="h-8 w-8 text-purple-600" />
                    </div>
                  </div>
                </div>

                {/* SEO Scores */}
                <div className="space-y-4">
                  <h4 className="text-md font-semibold text-gray-900">SEO Scores</h4>
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div className={`p-4 rounded-lg ${getScoreBg(seoAnalysis.title_analysis.score)}`}>
                      <div className="flex items-center justify-between">
                        <span className="font-medium text-gray-900">Title</span>
                        <span className={`font-bold ${getScoreColor(seoAnalysis.title_analysis.score)}`}>
                          {seoAnalysis.title_analysis.score}%
                        </span>
                      </div>
                    </div>
                    <div className={`p-4 rounded-lg ${getScoreBg(seoAnalysis.description_analysis.score)}`}>
                      <div className="flex items-center justify-between">
                        <span className="font-medium text-gray-900">Description</span>
                        <span className={`font-bold ${getScoreColor(seoAnalysis.description_analysis.score)}`}>
                          {seoAnalysis.description_analysis.score}%
                        </span>
                      </div>
                    </div>
                    <div className={`p-4 rounded-lg ${getScoreBg(seoAnalysis.tags_analysis.score)}`}>
                      <div className="flex items-center justify-between">
                        <span className="font-medium text-gray-900">Tags</span>
                        <span className={`font-bold ${getScoreColor(seoAnalysis.tags_analysis.score)}`}>
                          {seoAnalysis.tags_analysis.score}%
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {activeTab === 'seo' && seoAnalysis && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">SEO Analysis</h3>

                {/* Title Analysis */}
                <div className="border rounded-lg p-4">
                  <div className="flex items-center justify-between mb-3">
                    <h4 className="font-semibold text-gray-900">Title Analysis</h4>
                    <span className={`font-bold ${getScoreColor(seoAnalysis.title_analysis.score)}`}>
                      {seoAnalysis.title_analysis.score}%
                    </span>
                  </div>
                  <div className="grid grid-cols-2 gap-4 mb-3 text-sm">
                    <div>
                      <span className="text-gray-600">Word Count:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.title_analysis.word_count}</span>
                    </div>
                    <div>
                      <span className="text-gray-600">Character Count:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.title_analysis.char_count}</span>
                    </div>
                  </div>
                  {seoAnalysis.title_analysis.suggestions.length > 0 && (
                    <div>
                      <p className="text-sm font-medium text-gray-900 mb-2">Suggestions:</p>
                      <ul className="space-y-1">
                        {seoAnalysis.title_analysis.suggestions.map((suggestion, index) => (
                          <li key={index} className="text-sm text-blue-600 flex items-start">
                            <CheckCircle className="h-4 w-4 mt-0.5 mr-2 flex-shrink-0" />
                            {suggestion}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>

                {/* Description Analysis */}
                <div className="border rounded-lg p-4">
                  <div className="flex items-center justify-between mb-3">
                    <h4 className="font-semibold text-gray-900">Description Analysis</h4>
                    <span className={`font-bold ${getScoreColor(seoAnalysis.description_analysis.score)}`}>
                      {seoAnalysis.description_analysis.score}%
                    </span>
                  </div>
                  <div className="grid grid-cols-2 gap-4 mb-3 text-sm">
                    <div>
                      <span className="text-gray-600">Word Count:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.description_analysis.word_count}</span>
                    </div>
                    <div>
                      <span className="text-gray-600">Character Count:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.description_analysis.char_count}</span>
                    </div>
                  </div>
                  {seoAnalysis.description_analysis.issues.length > 0 && (
                    <div className="mb-3">
                      <p className="text-sm font-medium text-gray-900 mb-2">Issues:</p>
                      <ul className="space-y-1">
                        {seoAnalysis.description_analysis.issues.map((issue, index) => (
                          <li key={index} className="text-sm text-red-600 flex items-start">
                            <AlertTriangle className="h-4 w-4 mt-0.5 mr-2 flex-shrink-0" />
                            {issue}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  {seoAnalysis.description_analysis.suggestions.length > 0 && (
                    <div>
                      <p className="text-sm font-medium text-gray-900 mb-2">Suggestions:</p>
                      <ul className="space-y-1">
                        {seoAnalysis.description_analysis.suggestions.map((suggestion, index) => (
                          <li key={index} className="text-sm text-blue-600 flex items-start">
                            <CheckCircle className="h-4 w-4 mt-0.5 mr-2 flex-shrink-0" />
                            {suggestion}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>

                {/* Tags Analysis */}
                <div className="border rounded-lg p-4">
                  <div className="flex items-center justify-between mb-3">
                    <h4 className="font-semibold text-gray-900">Tags Analysis</h4>
                    <span className={`font-bold ${getScoreColor(seoAnalysis.tags_analysis.score)}`}>
                      {seoAnalysis.tags_analysis.score}%
                    </span>
                  </div>
                  <div className="grid grid-cols-2 gap-4 mb-3 text-sm">
                    <div>
                      <span className="text-gray-600">Tag Count:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.tags_analysis.tag_count}</span>
                    </div>
                    <div>
                      <span className="text-gray-600">Avg Tag Length:</span>
                      <span className="ml-2 font-medium">{seoAnalysis.tags_analysis.avg_tag_length}</span>
                    </div>
                  </div>
                  {seoAnalysis.tags_analysis.suggestions.length > 0 && (
                    <div>
                      <p className="text-sm font-medium text-gray-900 mb-2">Suggestions:</p>
                      <ul className="space-y-1">
                        {seoAnalysis.tags_analysis.suggestions.map((suggestion, index) => (
                          <li key={index} className="text-sm text-blue-600 flex items-start">
                            <CheckCircle className="h-4 w-4 mt-0.5 mr-2 flex-shrink-0" />
                            {suggestion}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </div>
            )}

            {activeTab === 'optimization' && seoAnalysis && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">Optimization Recommendations</h3>

                <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                  <div className="flex items-start">
                    <Zap className="h-5 w-5 text-blue-600 mt-1 mr-3 flex-shrink-0" />
                    <div>
                      <h4 className="font-medium text-blue-900 mb-2">Priority Actions</h4>
                      <ul className="space-y-2">
                        {seoAnalysis.optimization_suggestions.map((suggestion, index) => (
                          <li key={index} className="text-sm text-blue-800 flex items-start">
                            <span className="mr-2">•</span>
                            {suggestion}
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                </div>

                {/* Action Buttons */}
                <div className="flex flex-wrap gap-3">
                  <button className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors">
                    Generate Optimized Title
                  </button>
                  <button className="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 transition-colors">
                    Improve Description
                  </button>
                  <button className="bg-purple-600 text-white px-4 py-2 rounded-lg hover:bg-purple-700 transition-colors">
                    Suggest Tags
                  </button>
                  <button className="bg-orange-600 text-white px-4 py-2 rounded-lg hover:bg-orange-700 transition-colors">
                    Create Thumbnail
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}