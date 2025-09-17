'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { TrendingUp, TrendingDown, Eye, ThumbsUp, Clock, Users, BarChart3, PieChart, Calendar, Filter } from 'lucide-react';
import { useUser } from '@/contexts/UserContext';
import LoginModal from '@/components/LoginModal';

export default function AnalyticsPage() {
  const { user, selectedChannel, isLoggedIn } = useUser();
  const [timeRange, setTimeRange] = useState('30d');
  const [selectedMetric, setSelectedMetric] = useState('views');
  const [analyticsData, setAnalyticsData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [showLoginModal, setShowLoginModal] = useState(false);

  useEffect(() => {
    if (!isLoggedIn) {
      setShowLoginModal(true);
    } else {
      fetchAnalyticsData();
    }
  }, [timeRange, isLoggedIn, selectedChannel]);

  const fetchAnalyticsData = async () => {
    setLoading(true);
    try {
      const channelParam = selectedChannel ? `&channel_id=${selectedChannel.id}` : '';
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/analytics/?date_range=${timeRange}${channelParam}`);
      const data = await response.json();
      if (data.status === 'success') {
        setAnalyticsData(data);
      }
    } catch (error) {
      console.error('Error fetching analytics:', error);
      // Keep using fallback mock data
    } finally {
      setLoading(false);
    }
  };

  // Use API data if available, otherwise fallback to mock data
  const overviewStats = analyticsData ? {
    totalViews: {
      value: analyticsData.channel_metrics?.total_views || 1250000,
      change: analyticsData.performance_trends?.views_trend || 12.5,
      trend: analyticsData.performance_trends?.views_trend > 0 ? 'up' : 'down'
    },
    totalSubscribers: {
      value: analyticsData.channel_metrics?.total_subscribers || 45600,
      change: analyticsData.performance_trends?.subscriber_trend || 8.3,
      trend: analyticsData.performance_trends?.subscriber_trend > 0 ? 'up' : 'down'
    },
    avgEngagement: {
      value: analyticsData.channel_metrics?.average_engagement_rate || 4.7,
      change: analyticsData.performance_trends?.engagement_trend || -2.1,
      trend: analyticsData.performance_trends?.engagement_trend > 0 ? 'up' : 'down'
    },
    watchTime: {
      value: analyticsData.channel_metrics?.total_watch_time_hours || 125000,
      change: analyticsData.performance_trends?.watch_time_trend || 15.2,
      trend: analyticsData.performance_trends?.watch_time_trend > 0 ? 'up' : 'down'
    }
  } : {
    totalViews: { value: 1250000, change: 12.5, trend: 'up' },
    totalSubscribers: { value: 45600, change: 8.3, trend: 'up' },
    avgEngagement: { value: 4.7, change: -2.1, trend: 'down' },
    watchTime: { value: 125000, change: 15.2, trend: 'up' }
  };

  const topVideos = [
    {
      id: 1,
      title: 'Amazing nursery rhymes for kids - Fun Learning',
      thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
      views: 125000,
      engagement: 4.8,
      duration: '3:45',
      publishedAt: '2 days ago',
      viqScore: 78,
      language: 'English'
    },
    {
      id: 2,
      title: 'बच्चों के लिए अद्भुत नर्सरी छंद - मजेदार शिक्षा',
      thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
      views: 89000,
      engagement: 5.2,
      duration: '4:12',
      publishedAt: '5 days ago',
      viqScore: 82,
      language: 'Hindi'
    },
    {
      id: 3,
      title: 'ਬੱਚਿਆਂ ਲਈ ਮਜ਼ੇਦਾਰ ਨਰਸਰੀ ਛੰਦ - ਸਿੱਖਣ',
      thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg',
      views: 67000,
      engagement: 4.5,
      duration: '3:28',
      publishedAt: '1 week ago',
      viqScore: 75,
      language: 'Punjabi'
    }
  ];

  const channelGrowth = [
    { month: 'Jan', subscribers: 12000, views: 850000 },
    { month: 'Feb', subscribers: 15500, views: 920000 },
    { month: 'Mar', subscribers: 18200, views: 1100000 },
    { month: 'Apr', subscribers: 22800, views: 1350000 },
    { month: 'May', subscribers: 28900, views: 1580000 },
    { month: 'Jun', subscribers: 35200, views: 1820000 },
    { month: 'Jul', subscribers: 45600, views: 2100000 }
  ];

  const audienceDemo = {
    ageGroups: [
      { age: '13-17', percentage: 15, color: 'bg-blue-500' },
      { age: '18-24', percentage: 28, color: 'bg-purple-500' },
      { age: '25-34', percentage: 32, color: 'bg-green-500' },
      { age: '35-44', percentage: 18, color: 'bg-yellow-500' },
      { age: '45-54', percentage: 5, color: 'bg-red-500' },
      { age: '55+', percentage: 2, color: 'bg-gray-500' }
    ],
    topCountries: [
      { country: 'India', percentage: 45, flag: '🇮🇳' },
      { country: 'United States', percentage: 25, flag: '🇺🇸' },
      { country: 'Canada', percentage: 12, flag: '🇨🇦' },
      { country: 'United Kingdom', percentage: 8, flag: '🇬🇧' },
      { country: 'Australia', percentage: 10, flag: '🇦🇺' }
    ]
  };

  const formatNumber = (num: number) => {
    if (num >= 1000000) {
      return `${(num / 1000000).toFixed(1)}M`;
    } else if (num >= 1000) {
      return `${(num / 1000).toFixed(1)}K`;
    }
    return num.toString();
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 60) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <Link href="/" className="flex items-center space-x-3">
                <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold">V</div>
                <div className="text-xl font-bold text-gray-900">VidGenius AI</div>
              </Link>
              <div className="text-2xl font-bold text-gray-900">Analytics Center</div>
            </div>

            <div className="flex items-center space-x-4">
              <select
                value={timeRange}
                onChange={(e) => setTimeRange(e.target.value)}
                className="border border-gray-300 rounded-lg px-3 py-2 bg-white text-sm"
              >
                <option value="7d">Last 7 days</option>
                <option value="30d">Last 30 days</option>
                <option value="90d">Last 90 days</option>
                <option value="1y">Last year</option>
              </select>
              <Link href="/dashboard" className="text-gray-600 hover:text-blue-600">Back to Dashboard</Link>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-6 py-8">
        {loading ? (
          <div className="text-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
            <p className="text-gray-600">Loading analytics data...</p>
          </div>
        ) : (
          <>
        {/* Overview Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="bg-white p-6 rounded-2xl shadow-lg border">
            <div className="flex items-center justify-between mb-4">
              <div className="p-3 bg-blue-100 rounded-xl">
                <Eye className="w-6 h-6 text-blue-600" />
              </div>
              <div className={`flex items-center text-sm font-medium ${
                overviewStats.totalViews.trend === 'up' ? 'text-green-600' : 'text-red-600'
              }`}>
                {overviewStats.totalViews.trend === 'up' ? <TrendingUp className="w-4 h-4 mr-1" /> : <TrendingDown className="w-4 h-4 mr-1" />}
                {overviewStats.totalViews.change}%
              </div>
            </div>
            <div className="text-3xl font-bold text-gray-900 mb-1">{formatNumber(overviewStats.totalViews.value)}</div>
            <div className="text-gray-600 text-sm">Total Views</div>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow-lg border">
            <div className="flex items-center justify-between mb-4">
              <div className="p-3 bg-purple-100 rounded-xl">
                <Users className="w-6 h-6 text-purple-600" />
              </div>
              <div className={`flex items-center text-sm font-medium ${
                overviewStats.totalSubscribers.trend === 'up' ? 'text-green-600' : 'text-red-600'
              }`}>
                {overviewStats.totalSubscribers.trend === 'up' ? <TrendingUp className="w-4 h-4 mr-1" /> : <TrendingDown className="w-4 h-4 mr-1" />}
                {overviewStats.totalSubscribers.change}%
              </div>
            </div>
            <div className="text-3xl font-bold text-gray-900 mb-1">{formatNumber(overviewStats.totalSubscribers.value)}</div>
            <div className="text-gray-600 text-sm">Total Subscribers</div>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow-lg border">
            <div className="flex items-center justify-between mb-4">
              <div className="p-3 bg-green-100 rounded-xl">
                <ThumbsUp className="w-6 h-6 text-green-600" />
              </div>
              <div className={`flex items-center text-sm font-medium ${
                overviewStats.avgEngagement.trend === 'up' ? 'text-green-600' : 'text-red-600'
              }`}>
                {overviewStats.avgEngagement.trend === 'up' ? <TrendingUp className="w-4 h-4 mr-1" /> : <TrendingDown className="w-4 h-4 mr-1" />}
                {Math.abs(overviewStats.avgEngagement.change)}%
              </div>
            </div>
            <div className="text-3xl font-bold text-gray-900 mb-1">{overviewStats.avgEngagement.value}%</div>
            <div className="text-gray-600 text-sm">Avg Engagement</div>
          </div>

          <div className="bg-white p-6 rounded-2xl shadow-lg border">
            <div className="flex items-center justify-between mb-4">
              <div className="p-3 bg-orange-100 rounded-xl">
                <Clock className="w-6 h-6 text-orange-600" />
              </div>
              <div className={`flex items-center text-sm font-medium ${
                overviewStats.watchTime.trend === 'up' ? 'text-green-600' : 'text-red-600'
              }`}>
                {overviewStats.watchTime.trend === 'up' ? <TrendingUp className="w-4 h-4 mr-1" /> : <TrendingDown className="w-4 h-4 mr-1" />}
                {overviewStats.watchTime.change}%
              </div>
            </div>
            <div className="text-3xl font-bold text-gray-900 mb-1">{formatNumber(overviewStats.watchTime.value)}h</div>
            <div className="text-gray-600 text-sm">Watch Time</div>
          </div>
        </div>

        <div className="grid lg:grid-cols-3 gap-8">
          {/* Main Content */}
          <div className="lg:col-span-2 space-y-8">
            {/* Growth Chart */}
            <div className="bg-white p-6 rounded-2xl shadow-lg border">
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-xl font-bold text-gray-900">Channel Growth</h2>
                <div className="flex space-x-2">
                  <button
                    onClick={() => setSelectedMetric('views')}
                    className={`px-3 py-1 rounded-lg text-sm font-medium ${
                      selectedMetric === 'views' ? 'bg-blue-100 text-blue-700' : 'text-gray-600 hover:bg-gray-100'
                    }`}
                  >
                    Views
                  </button>
                  <button
                    onClick={() => setSelectedMetric('subscribers')}
                    className={`px-3 py-1 rounded-lg text-sm font-medium ${
                      selectedMetric === 'subscribers' ? 'bg-blue-100 text-blue-700' : 'text-gray-600 hover:bg-gray-100'
                    }`}
                  >
                    Subscribers
                  </button>
                </div>
              </div>

              {/* Simple Chart Visualization */}
              <div className="h-64 flex items-end space-x-4">
                {channelGrowth.map((data, index) => (
                  <div key={data.month} className="flex-1 flex flex-col items-center">
                    <div
                      className="w-full bg-gradient-to-t from-blue-500 to-purple-500 rounded-t-lg"
                      style={{
                        height: `${selectedMetric === 'views'
                          ? (data.views / Math.max(...channelGrowth.map(d => d.views))) * 200
                          : (data.subscribers / Math.max(...channelGrowth.map(d => d.subscribers))) * 200}px`
                      }}
                    />
                    <div className="text-xs text-gray-600 mt-2">{data.month}</div>
                  </div>
                ))}
              </div>
            </div>

            {/* Top Performing Videos */}
            <div className="bg-white p-6 rounded-2xl shadow-lg border">
              <h2 className="text-xl font-bold text-gray-900 mb-6">Top Performing Videos</h2>
              <div className="space-y-4">
                {topVideos.map((video) => (
                  <div key={video.id} className="flex items-center space-x-4 p-4 border rounded-xl hover:bg-gray-50">
                    <div className="relative">
                      <img
                        src={video.thumbnail}
                        alt={video.title}
                        className="w-24 h-16 object-cover rounded-lg"
                      />
                      <div className="absolute bottom-1 right-1 bg-black text-white text-xs px-1 rounded">
                        {video.duration}
                      </div>
                    </div>

                    <div className="flex-1">
                      <h3 className="font-semibold text-gray-900 mb-1 line-clamp-2">{video.title}</h3>
                      <div className="flex items-center space-x-4 text-sm text-gray-600">
                        <span>👁️ {formatNumber(video.views)} views</span>
                        <span>👍 {video.engagement}% engagement</span>
                        <span>{video.publishedAt}</span>
                        <span className="text-xs text-gray-500">{video.language}</span>
                      </div>
                    </div>

                    <div className="text-right">
                      <div className={`inline-block px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(video.viqScore)}`}>
                        VIQ: {video.viqScore}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Audience Demographics */}
            <div className="bg-white p-6 rounded-2xl shadow-lg border">
              <h3 className="text-lg font-bold text-gray-900 mb-4">Age Demographics</h3>
              <div className="space-y-3">
                {audienceDemo.ageGroups.map((group) => (
                  <div key={group.age} className="flex items-center space-x-3">
                    <div className="text-sm text-gray-600 w-12">{group.age}</div>
                    <div className="flex-1 bg-gray-200 rounded-full h-2">
                      <div
                        className={`h-2 rounded-full ${group.color}`}
                        style={{ width: `${group.percentage}%` }}
                      />
                    </div>
                    <div className="text-sm text-gray-900 w-10">{group.percentage}%</div>
                  </div>
                ))}
              </div>
            </div>

            {/* Top Countries */}
            <div className="bg-white p-6 rounded-2xl shadow-lg border">
              <h3 className="text-lg font-bold text-gray-900 mb-4">Top Countries</h3>
              <div className="space-y-3">
                {audienceDemo.topCountries.map((country) => (
                  <div key={country.country} className="flex items-center justify-between">
                    <div className="flex items-center space-x-2">
                      <span className="text-lg">{country.flag}</span>
                      <span className="text-sm text-gray-900">{country.country}</span>
                    </div>
                    <span className="text-sm text-gray-600">{country.percentage}%</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Quick Actions */}
            <div className="bg-white p-6 rounded-2xl shadow-lg border">
              <h3 className="text-lg font-bold text-gray-900 mb-4">Quick Actions</h3>
              <div className="space-y-3">
                <button
                  onClick={() => alert(`${analyticsData?.recommendations?.length || 3} recommendations available for optimization!`)}
                  className="w-full text-left p-3 rounded-xl bg-blue-50 text-blue-700 hover:bg-blue-100 transition-colors"
                >
                  📊 Generate Report
                </button>
                <button
                  onClick={() => window.open('/performance', '_blank')}
                  className="w-full text-left p-3 rounded-xl bg-green-50 text-green-700 hover:bg-green-100 transition-colors"
                >
                  🚀 Optimize Low Performers
                </button>
                <button
                  onClick={() => alert('A/B Title Testing feature coming soon! Currently analyzing your top performing titles.')}
                  className="w-full text-left p-3 rounded-xl bg-purple-50 text-purple-700 hover:bg-purple-100 transition-colors"
                >
                  📈 A/B Test Titles
                </button>
                <button
                  onClick={() => window.open('/keywords', '_blank')}
                  className="w-full text-left p-3 rounded-xl bg-orange-50 text-orange-700 hover:bg-orange-100 transition-colors"
                >
                  🎯 Find Keywords
                </button>
              </div>
            </div>
          </div>
        </div>
        </>
        )}
      </div>

      <LoginModal isOpen={showLoginModal} onClose={() => setShowLoginModal(false)} />
    </div>
  );
}