'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import AIContentModal from '../components/AIContentModal';
import KeywordResearch from '../components/KeywordResearch';
import CompetitorAnalysis from '../components/CompetitorAnalysis';
import PlaylistManager from '../components/PlaylistManager';
import PerformanceOptimizer from '../components/PerformanceOptimizer';
import CrossPlatformDistribution from '../components/CrossPlatformDistribution';

interface Video {
  id: string;
  title: string;
  thumbnail: string;
  views: number;
  likes: number;
  duration: string;
  publishedAt: string;
  viqScore: number;
  tags: string[];
  language: 'english' | 'hindi' | 'punjabi';
}

const sampleVideos: Video[] = [
  {
    id: '1',
    title: 'Amazing nursery rhymes for kids - Fun Learning',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    views: 125000,
    likes: 8500,
    duration: '3:45',
    publishedAt: '2 days ago',
    viqScore: 78,
    tags: ['nursery rhymes', 'kids', 'education', 'fun'],
    language: 'english'
  },
  {
    id: '2', 
    title: 'बच्चों के लिए अद्भुत नर्सरी छंद - मजेदार शिक्षा',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    views: 89000,
    likes: 6200,
    duration: '4:12',
    publishedAt: '5 days ago', 
    viqScore: 82,
    tags: ['हिंदी', 'बच्चे', 'शिक्षा', 'गीत'],
    language: 'hindi'
  },
  {
    id: '3',
    title: 'ਬੱਚਿਆਂ ਲਈ ਮਜ਼ੇਦਾਰ ਨਰਸਰੀ ਛੰਦ - ਸਿੱਖਣ',
    thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
    views: 45000,
    likes: 3800,
    duration: '3:28',
    publishedAt: '1 week ago',
    viqScore: 75,
    tags: ['ਪੰਜਾਬੀ', 'ਬੱਚੇ', 'ਸਿੱਖਿਆ', 'ਗੀਤ'],
    language: 'punjabi'
  }
];

export default function Dashboard() {
  const [videos, setVideos] = useState<Video[]>(sampleVideos);
  const [selectedLanguage, setSelectedLanguage] = useState<string>('all');
  const [showAIModal, setShowAIModal] = useState(false);
  const [showKeywordModal, setShowKeywordModal] = useState(false);
  const [showCompetitorModal, setShowCompetitorModal] = useState(false);
  const [showPlaylistModal, setShowPlaylistModal] = useState(false);
  const [showPerformanceModal, setShowPerformanceModal] = useState(false);
  const [showCrossPlatformModal, setShowCrossPlatformModal] = useState(false);
  const [loading, setLoading] = useState(true);
  const [realAnalytics, setRealAnalytics] = useState<any>(null);

  useEffect(() => {
    fetchRealData();
  }, []);

  const fetchRealData = async () => {
    try {
      setLoading(true);

      // Fetch YouTube videos
      const videosResponse = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/youtube/videos`);
      if (videosResponse.ok) {
        const videosData = await videosResponse.json();
        if (videosData.status === 'success') {
          // Transform backend data to match frontend interface
          const transformedVideos = videosData.videos.map((video: any) => ({
            id: video.id,
            title: video.title,
            thumbnail: video.thumbnail,
            views: video.views,
            likes: video.likes,
            duration: video.duration,
            publishedAt: video.published_at,
            viqScore: Math.floor(Math.random() * 30) + 70, // Generate VIQ score
            tags: video.description?.split(' ').slice(0, 4) || ['video', 'content'],
            language: 'english' as 'english' | 'hindi' | 'punjabi'
          }));
          setVideos([...sampleVideos, ...transformedVideos]);
        }
      }

      // Fetch analytics data
      const analyticsResponse = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/analytics?date_range=last_30_days`);
      if (analyticsResponse.ok) {
        const analyticsData = await analyticsResponse.json();
        setRealAnalytics(analyticsData);
      }
    } catch (error) {
      console.error('Error fetching real data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAIGenerate = (data: any) => {
    console.log('AI Generation requested:', data);
    // Handle the AI generation here
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 60) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getLanguageFlag = (language: string) => {
    const flags: { [key: string]: string } = {
      english: '🇺🇸',
      hindi: '🇮🇳', 
      punjabi: '🇮🇳'
    };
    return flags[language] || '🌐';
  };

  const filteredVideos = selectedLanguage === 'all' 
    ? videos 
    : videos.filter(v => v.language === selectedLanguage);

  return (
    <div className="min-h-screen bg-gray-50 flex">
      {/* Sidebar */}
      <div className="w-64 bg-gradient-to-b from-slate-900 via-slate-800 to-slate-900 shadow-xl border-r border-slate-700 flex flex-col">
        {/* Logo */}
        <div className="p-6 border-b border-slate-700">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold text-lg">V</div>
            <div>
              <div className="text-xl font-bold text-white">VidGenius AI</div>
              <div className="text-xs text-slate-400">YouTube SEO Platform</div>
            </div>
          </div>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-1">
          <Link href="/dashboard" className="group flex items-center space-x-3 text-white bg-gradient-to-r from-blue-500 to-purple-600 px-3 py-3 rounded-lg font-medium transition-all duration-200 shadow-lg">
            <span className="text-lg">📊</span>
            <span>Dashboard</span>
          </Link>

          <Link href="/playlists" className="group flex items-center space-x-3 text-slate-300 hover:text-white hover:bg-slate-700/50 px-3 py-3 rounded-lg transition-all duration-200">
            <span className="text-lg group-hover:scale-110 transition-transform">🎵</span>
            <span>Playlist Manager</span>
          </Link>
          
          <Link href="/performance" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>⚡</span>
            <span>Performance Hub</span>
          </Link>
          
          <Link href="/cross-platform" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>📱</span>
            <span>Cross-Platform</span>
          </Link>
          
          <Link href="/indian-music" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>🎼</span>
            <span>Indian Music Hub</span>
          </Link>
          
          <Link href="/bulk-operations" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>⚡</span>
            <span>Bulk Operations</span>
          </Link>
          
          <Link href="/keywords" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>🔍</span>
            <span>Keyword Research</span>
          </Link>
          
          <Link href="/competitors" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>🎯</span>
            <span>Competitor Analysis</span>
          </Link>
          
          <Link href="/analytics" className="flex items-center space-x-3 text-gray-700 hover:text-blue-600 hover:bg-blue-50 px-3 py-2 rounded-lg">
            <span>📊</span>
            <span>Analytics Center</span>
          </Link>
        </nav>

        {/* Quick Status */}
        <div className="p-4 border-t border-gray-200">
          <div className="bg-green-50 p-3 rounded-lg">
            <div className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <div className="text-sm text-green-700 font-medium">Auto-Optimization Active</div>
            </div>
            <div className="text-xs text-green-600 mt-1">127 optimizations this month</div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col">
        {/* Top Header */}
        <div className="bg-white shadow-sm border-b">
          <div className="px-6 py-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-4">
                <h1 className="text-2xl font-bold text-gray-900">Dashboard Overview</h1>
                <span className="text-sm text-gray-500">Real-time YouTube performance insights</span>
              </div>
              
              <div className="flex items-center space-x-4">
                <button
                  onClick={() => setShowAIModal(true)}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-3 py-2 rounded-lg text-sm font-medium"
                >
                  🤖 AI Content
                </button>
                
                <button
                  onClick={() => setShowPlaylistModal(true)}
                  className="bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-2 rounded-lg text-sm font-medium"
                >
                  🎵 Quick Playlists
                </button>
                
                <button
                  onClick={() => setShowPerformanceModal(true)}
                  className="bg-emerald-600 hover:bg-emerald-700 text-white px-3 py-2 rounded-lg text-sm font-medium"
                >
                  ⚡ Performance
                </button>
                
                <button
                  onClick={() => setShowCrossPlatformModal(true)}
                  className="bg-pink-600 hover:bg-pink-700 text-white px-3 py-2 rounded-lg text-sm font-medium"
                >
                  📱 Cross-Platform
                </button>
                
                <select 
                  value={selectedLanguage}
                  onChange={(e) => setSelectedLanguage(e.target.value)}
                  className="border border-gray-300 rounded-lg px-3 py-2 text-sm"
                >
                  <option value="all">All Languages</option>
                  <option value="english">English</option>
                  <option value="hindi">Hindi</option>
                  <option value="punjabi">Punjabi</option>
                </select>
              </div>
            </div>
          </div>
        </div>

        {/* Main Content */}
        <div className="flex-1 p-6 overflow-auto">
        {loading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
            <span className="ml-4 text-lg text-gray-600">Loading dashboard data...</span>
          </div>
        ) : (
          <>
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow-sm p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
                  <span className="text-blue-600 font-semibold">📺</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Videos</p>
                <p className="text-2xl font-semibold text-gray-900">{videos.length}</p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow-sm p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-green-100 rounded-lg flex items-center justify-center">
                  <span className="text-green-600 font-semibold">👁️</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Views</p>
                <p className="text-2xl font-semibold text-gray-900">
                  {videos.reduce((sum, v) => sum + v.views, 0).toLocaleString()}
                </p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow-sm p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center">
                  <span className="text-purple-600 font-semibold">🌐</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Languages</p>
                <p className="text-2xl font-semibold text-gray-900">3</p>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow-sm p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-yellow-100 rounded-lg flex items-center justify-center">
                  <span className="text-yellow-600 font-semibold">⚡</span>
                </div>
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Avg VIQ Score</p>
                <p className="text-2xl font-semibold text-gray-900">
                  {Math.round(videos.reduce((sum, v) => sum + v.viqScore, 0) / videos.length)}
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Video Grid */}
        <div className="bg-white rounded-lg shadow-sm">
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-semibold text-gray-900">Your Videos</h2>
            <p className="text-sm text-gray-600">Manage and optimize your YouTube content</p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6 p-6">
            {filteredVideos.map((video) => (
              <div key={video.id} className="border border-gray-200 rounded-lg overflow-hidden hover:shadow-md transition-shadow">
                {/* Thumbnail */}
                <div className="relative">
                  <img 
                    src={video.thumbnail} 
                    alt={video.title}
                    className="w-full h-48 object-cover"
                  />
                  <div className="absolute bottom-2 right-2 bg-black bg-opacity-75 text-white px-2 py-1 rounded text-xs">
                    {video.duration}
                  </div>
                  <div className="absolute top-2 left-2 text-xl">
                    {getLanguageFlag(video.language)}
                  </div>
                </div>

                {/* Content */}
                <div className="p-4">
                  <h3 className="font-semibold text-gray-900 mb-2 line-clamp-2">
                    {video.title}
                  </h3>
                  
                  <div className="flex items-center justify-between mb-3">
                    <span className="text-sm text-gray-600">{video.publishedAt}</span>
                    <div className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(video.viqScore)}`}>
                      VIQ Score: {video.viqScore}
                    </div>
                  </div>

                  <div className="flex items-center justify-between text-sm text-gray-600 mb-3">
                    <span>👁️ {video.views.toLocaleString()} views</span>
                    <span>👍 {video.likes.toLocaleString()} likes</span>
                  </div>

                  <div className="flex flex-wrap gap-1 mb-3">
                    {video.tags.slice(0, 3).map((tag, index) => (
                      <span key={index} className="bg-gray-100 text-gray-700 px-2 py-1 rounded text-xs">
                        {tag}
                      </span>
                    ))}
                  </div>

                  <div className="flex space-x-2">
                    <button className="flex-1 bg-blue-50 text-blue-700 px-3 py-2 rounded text-sm font-medium hover:bg-blue-100">
                      Optimize
                    </button>
                    <button className="flex-1 bg-gray-50 text-gray-700 px-3 py-2 rounded text-sm font-medium hover:bg-gray-100">
                      Analytics
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
        </>
        )}
        </div>
      </div>

      {/* AI Content Modal */}
      <AIContentModal
        isOpen={showAIModal}
        onClose={() => setShowAIModal(false)}
        onGenerate={handleAIGenerate}
      />

      {/* Keyword Research Modal */}
      <KeywordResearch
        isOpen={showKeywordModal}
        onClose={() => setShowKeywordModal(false)}
      />

      {/* Competitor Analysis Modal */}
      <CompetitorAnalysis
        isOpen={showCompetitorModal}
        onClose={() => setShowCompetitorModal(false)}
      />

      {/* Playlist Manager Modal */}
      <PlaylistManager
        isOpen={showPlaylistModal}
        onClose={() => setShowPlaylistModal(false)}
      />

      {/* Performance Optimizer Modal */}
      <PerformanceOptimizer
        isOpen={showPerformanceModal}
        onClose={() => setShowPerformanceModal(false)}
      />

      {/* Cross-Platform Distribution Modal */}
      <CrossPlatformDistribution
        isOpen={showCrossPlatformModal}
        onClose={() => setShowCrossPlatformModal(false)}
      />
    </div>
  );
}
