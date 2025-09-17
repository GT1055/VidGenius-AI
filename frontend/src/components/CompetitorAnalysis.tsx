'use client';

import { useState } from 'react';

interface CompetitorData {
  channelName: string;
  subscribers: number;
  totalViews: number;
  videosCount: number;
  avgViews: number;
  uploadFrequency: string;
  topKeywords: string[];
  recentVideos: CompetitorVideo[];
  performance: 'excellent' | 'good' | 'average' | 'poor';
  language: string;
}

interface CompetitorVideo {
  title: string;
  views: number;
  likes: number;
  duration: string;
  uploadDate: string;
  thumbnail: string;
}

const sampleCompetitors: CompetitorData[] = [
  {
    channelName: 'Kids Learning Hub',
    subscribers: 2500000,
    totalViews: 150000000,
    videosCount: 450,
    avgViews: 333000,
    uploadFrequency: '3 videos/week',
    topKeywords: ['nursery rhymes', 'kids songs', 'educational', 'children learning'],
    performance: 'excellent',
    language: 'English',
    recentVideos: [
      {
        title: 'ABC Song for Children | Learning Letters',
        views: 850000,
        likes: 12500,
        duration: '3:45',
        uploadDate: '2 days ago',
        thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg'
      },
      {
        title: 'Numbers 1-10 Song | Educational Video',
        views: 750000,
        likes: 11200,
        duration: '4:20',
        uploadDate: '5 days ago',
        thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg'
      }
    ]
  },
  {
    channelName: 'बाल शिक्षा केंद्र',
    subscribers: 1200000,
    totalViews: 80000000,
    videosCount: 320,
    avgViews: 250000,
    uploadFrequency: '2 videos/week',
    topKeywords: ['हिंदी गीत', 'बच्चों के लिए', 'शिक्षाप्रद', 'नर्सरी राइम्स'],
    performance: 'good',
    language: 'Hindi',
    recentVideos: [
      {
        title: 'अ आ इ ई | हिंदी वर्णमाला गीत',
        views: 450000,
        likes: 8500,
        duration: '5:15',
        uploadDate: '1 day ago',
        thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg'
      }
    ]
  },
  {
    channelName: 'ਪੰਜਾਬੀ ਬੱਚੇ TV',
    subscribers: 350000,
    totalViews: 25000000,
    videosCount: 180,
    avgViews: 138000,
    uploadFrequency: '1 video/week',
    topKeywords: ['ਪੰਜਾਬੀ ਗੀਤ', 'ਬੱਚਿਆਂ ਦੇ ਗੀਤ', 'ਸਿੱਖਿਆ', 'ਨਰਸਰੀ'],
    performance: 'average',
    language: 'Punjabi',
    recentVideos: [
      {
        title: 'ਗੁਰਮੁਖੀ ਸਿੱਖਣ ਲਈ ਗੀਤ',
        views: 85000,
        likes: 2100,
        duration: '6:30',
        uploadDate: '4 days ago',
        thumbnail: 'https://i.ytimg.com/vi/dQw4w9WgXcQ/mqdefault.jpg'
      }
    ]
  }
];

interface CompetitorAnalysisProps {
  isOpen: boolean;
  onClose: () => void;
}

export default function CompetitorAnalysis({ isOpen, onClose }: CompetitorAnalysisProps) {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedLanguage, setSelectedLanguage] = useState('all');
  const [competitors, setCompetitors] = useState<CompetitorData[]>(sampleCompetitors);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [selectedCompetitor, setSelectedCompetitor] = useState<CompetitorData | null>(null);

  const languages = [
    { code: 'all', name: 'All Languages', flag: '🌐' },
    { code: 'english', name: 'English', flag: '🇺🇸' },
    { code: 'hindi', name: 'हिंदी', flag: '🇮🇳' },
    { code: 'punjabi', name: 'ਪੰਜਾਬੀ', flag: '🇮🇳' }
  ];

  const handleAnalyze = async () => {
    if (!searchTerm.trim()) return;
    
    setIsAnalyzing(true);
    // Simulate API call
    setTimeout(() => {
      const newCompetitor: CompetitorData = {
        channelName: searchTerm,
        subscribers: Math.floor(Math.random() * 5000000),
        totalViews: Math.floor(Math.random() * 200000000),
        videosCount: Math.floor(Math.random() * 1000),
        avgViews: Math.floor(Math.random() * 500000),
        uploadFrequency: '2-3 videos/week',
        topKeywords: ['sample keyword 1', 'sample keyword 2', 'sample keyword 3'],
        performance: ['excellent', 'good', 'average', 'poor'][Math.floor(Math.random() * 4)] as any,
        language: 'English',
        recentVideos: []
      };
      setCompetitors([newCompetitor, ...competitors]);
      setSearchTerm('');
      setIsAnalyzing(false);
    }, 2000);
  };

  const getPerformanceColor = (performance: string) => {
    switch (performance) {
      case 'excellent': return 'text-green-600 bg-green-100';
      case 'good': return 'text-blue-600 bg-blue-100';
      case 'average': return 'text-yellow-600 bg-yellow-100';
      case 'poor': return 'text-red-600 bg-red-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const getPerformanceIcon = (performance: string) => {
    switch (performance) {
      case 'excellent': return '🔥';
      case 'good': return '👍';
      case 'average': return '👌';
      case 'poor': return '👎';
      default: return '📊';
    }
  };

  const filteredCompetitors = selectedLanguage === 'all' 
    ? competitors 
    : competitors.filter(c => c.language.toLowerCase() === selectedLanguage);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl w-full max-w-7xl max-h-[90vh] overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">🎯 Competitor Analysis</h2>
            <p className="text-sm text-gray-600">Analyze competing YouTube channels in your niche</p>
          </div>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600 text-2xl font-bold"
          >
            ×
          </button>
        </div>

        <div className="flex h-[calc(90vh-120px)]">
          {/* Left Panel - Search & List */}
          <div className="w-2/3 p-6 border-r overflow-y-auto">
            {/* Search Bar */}
            <div className="mb-6">
              <div className="flex space-x-4 mb-4">
                <div className="flex-1">
                  <input
                    type="text"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    placeholder="Enter channel name or URL to analyze"
                    className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    onKeyPress={(e) => e.key === 'Enter' && handleAnalyze()}
                  />
                </div>
                <select
                  value={selectedLanguage}
                  onChange={(e) => setSelectedLanguage(e.target.value)}
                  className="border border-gray-300 rounded-lg px-3 py-3"
                >
                  {languages.map(lang => (
                    <option key={lang.code} value={lang.code}>
                      {lang.flag} {lang.name}
                    </option>
                  ))}
                </select>
                <button
                  onClick={handleAnalyze}
                  disabled={isAnalyzing || !searchTerm.trim()}
                  className="bg-orange-600 hover:bg-orange-700 text-white px-6 py-3 rounded-lg font-medium disabled:opacity-50"
                >
                  {isAnalyzing ? '🔍 Analyzing...' : '🎯 Analyze'}
                </button>
              </div>
            </div>

            {/* Competitors List */}
            <div className="space-y-4">
              {filteredCompetitors.map((competitor, index) => (
                <div 
                  key={index} 
                  className={`border rounded-lg p-4 cursor-pointer transition-all ${
                    selectedCompetitor?.channelName === competitor.channelName 
                      ? 'border-orange-500 bg-orange-50' 
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                  onClick={() => setSelectedCompetitor(competitor)}
                >
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <h3 className="font-semibold text-lg text-gray-900">{competitor.channelName}</h3>
                      <p className="text-sm text-gray-600">{competitor.language}</p>
                    </div>
                    <div className={`px-3 py-1 rounded-full text-xs font-medium ${getPerformanceColor(competitor.performance)}`}>
                      {getPerformanceIcon(competitor.performance)} {competitor.performance.toUpperCase()}
                    </div>
                  </div>

                  <div className="grid grid-cols-4 gap-4 text-sm">
                    <div>
                      <p className="text-gray-600">Subscribers</p>
                      <p className="font-medium">{(competitor.subscribers / 1000000).toFixed(1)}M</p>
                    </div>
                    <div>
                      <p className="text-gray-600">Total Views</p>
                      <p className="font-medium">{(competitor.totalViews / 1000000).toFixed(0)}M</p>
                    </div>
                    <div>
                      <p className="text-gray-600">Videos</p>
                      <p className="font-medium">{competitor.videosCount}</p>
                    </div>
                    <div>
                      <p className="text-gray-600">Upload Freq.</p>
                      <p className="font-medium">{competitor.uploadFrequency}</p>
                    </div>
                  </div>

                  <div className="mt-3">
                    <p className="text-sm text-gray-600 mb-1">Top Keywords:</p>
                    <div className="flex flex-wrap gap-1">
                      {competitor.topKeywords.slice(0, 4).map((keyword, idx) => (
                        <span key={idx} className="bg-gray-100 text-gray-700 px-2 py-1 rounded text-xs">
                          {keyword}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Right Panel - Detailed Analysis */}
          <div className="w-1/3 p-6 overflow-y-auto">
            {selectedCompetitor ? (
              <div>
                <h3 className="text-xl font-bold text-gray-900 mb-4">
                  {selectedCompetitor.channelName}
                </h3>

                {/* Performance Metrics */}
                <div className="bg-gray-50 rounded-lg p-4 mb-6">
                  <h4 className="font-medium text-gray-900 mb-3">Performance Metrics</h4>
                  <div className="space-y-3">
                    <div className="flex justify-between">
                      <span className="text-sm text-gray-600">Avg Views per Video</span>
                      <span className="font-medium">{selectedCompetitor.avgViews.toLocaleString()}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-sm text-gray-600">Subscriber Rate</span>
                      <span className="font-medium">{((selectedCompetitor.subscribers / selectedCompetitor.videosCount)).toFixed(0)}/video</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-sm text-gray-600">View Rate</span>
                      <span className="font-medium">{((selectedCompetitor.avgViews / selectedCompetitor.subscribers) * 100).toFixed(1)}%</span>
                    </div>
                  </div>
                </div>

                {/* Top Keywords */}
                <div className="mb-6">
                  <h4 className="font-medium text-gray-900 mb-3">Top Keywords</h4>
                  <div className="space-y-2">
                    {selectedCompetitor.topKeywords.map((keyword, idx) => (
                      <div key={idx} className="flex items-center justify-between bg-white border rounded p-2">
                        <span className="text-sm">{keyword}</span>
                        <span className="text-xs text-gray-500">#{idx + 1}</span>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Recent Videos */}
                <div>
                  <h4 className="font-medium text-gray-900 mb-3">Recent Videos</h4>
                  <div className="space-y-3">
                    {selectedCompetitor.recentVideos.map((video, idx) => (
                      <div key={idx} className="border rounded-lg overflow-hidden">
                        <img src={video.thumbnail} alt={video.title} className="w-full h-24 object-cover" />
                        <div className="p-3">
                          <h5 className="text-sm font-medium text-gray-900 mb-1 line-clamp-2">
                            {video.title}
                          </h5>
                          <div className="flex items-center justify-between text-xs text-gray-600">
                            <span>{video.views.toLocaleString()} views</span>
                            <span>{video.uploadDate}</span>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            ) : (
              <div className="text-center text-gray-500 mt-20">
                <div className="text-6xl mb-4">🎯</div>
                <p>Select a competitor to view detailed analysis</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}