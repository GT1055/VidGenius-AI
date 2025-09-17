'use client';

import { useState } from 'react';

interface KeywordData {
  keyword: string;
  volume: number;
  difficulty: number;
  trend: 'up' | 'down' | 'stable';
  competition: 'low' | 'medium' | 'high';
  suggestions: string[];
}

interface KeywordResearchProps {
  isOpen: boolean;
  onClose: () => void;
}

const sampleKeywords: KeywordData[] = [
  {
    keyword: 'nursery rhymes for kids',
    volume: 45000,
    difficulty: 65,
    trend: 'up',
    competition: 'medium',
    suggestions: ['nursery rhymes hindi', 'nursery rhymes punjabi', 'kids songs', 'children songs']
  },
  {
    keyword: 'बच्चों के गीत',
    volume: 28000,
    difficulty: 45,
    trend: 'up',
    competition: 'low',
    suggestions: ['हिंदी बाल गीत', 'बच्चों के लिए गाना', 'शिक्षाप्रद गीत']
  },
  {
    keyword: 'ਬੱਚਿਆਂ ਦੇ ਗੀਤ',
    volume: 12000,
    difficulty: 35,
    trend: 'stable',
    competition: 'low',
    suggestions: ['ਪੰਜਾਬੀ ਨਰਸਰੀ ਛੰਦ', 'ਬੱਚਿਆਂ ਲਈ ਗਾਣੇ', 'ਸਿੱਖਿਆ ਗੀਤ']
  },
  {
    keyword: 'kids educational songs',
    volume: 67000,
    difficulty: 75,
    trend: 'up',
    competition: 'high',
    suggestions: ['learning songs kids', 'educational videos children', 'fun learning songs']
  }
];

export default function KeywordResearch({ isOpen, onClose }: KeywordResearchProps) {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedLanguage, setSelectedLanguage] = useState('all');
  const [keywords, setKeywords] = useState<KeywordData[]>(sampleKeywords);
  const [isSearching, setIsSearching] = useState(false);

  const languages = [
    { code: 'all', name: 'All Languages', flag: '🌐' },
    { code: 'english', name: 'English', flag: '🇺🇸' },
    { code: 'hindi', name: 'हिंदी', flag: '🇮🇳' },
    { code: 'punjabi', name: 'ਪੰਜਾਬੀ', flag: '🇮🇳' }
  ];

  const handleSearch = async () => {
    if (!searchTerm.trim()) return;
    
    setIsSearching(true);
    // Simulate API call
    setTimeout(() => {
      const newKeyword: KeywordData = {
        keyword: searchTerm,
        volume: Math.floor(Math.random() * 100000),
        difficulty: Math.floor(Math.random() * 100),
        trend: ['up', 'down', 'stable'][Math.floor(Math.random() * 3)] as 'up' | 'down' | 'stable',
        competition: ['low', 'medium', 'high'][Math.floor(Math.random() * 3)] as 'low' | 'medium' | 'high',
        suggestions: [`${searchTerm} tutorial`, `how to ${searchTerm}`, `${searchTerm} guide`, `${searchTerm} tips`]
      };
      setKeywords([newKeyword, ...keywords]);
      setSearchTerm('');
      setIsSearching(false);
    }, 1500);
  };

  const getDifficultyColor = (difficulty: number) => {
    if (difficulty <= 30) return 'text-green-600 bg-green-100';
    if (difficulty <= 70) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getCompetitionColor = (competition: string) => {
    switch (competition) {
      case 'low': return 'text-green-600 bg-green-100';
      case 'medium': return 'text-yellow-600 bg-yellow-100';
      case 'high': return 'text-red-600 bg-red-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  const getTrendIcon = (trend: string) => {
    switch (trend) {
      case 'up': return '📈';
      case 'down': return '📉';
      case 'stable': return '📊';
      default: return '📊';
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl w-full max-w-6xl max-h-[90vh] overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">🔍 Keyword Research</h2>
            <p className="text-sm text-gray-600">Discover high-performing keywords for your videos</p>
          </div>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600 text-2xl font-bold"
          >
            ×
          </button>
        </div>

        <div className="p-6">
          {/* Search Bar */}
          <div className="mb-6">
            <div className="flex space-x-4 mb-4">
              <div className="flex-1">
                <input
                  type="text"
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  placeholder="Enter keyword to research (e.g., nursery rhymes)"
                  className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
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
                onClick={handleSearch}
                disabled={isSearching || !searchTerm.trim()}
                className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg font-medium disabled:opacity-50"
              >
                {isSearching ? '🔍 Searching...' : '🔍 Research'}
              </button>
            </div>
          </div>

          {/* Results */}
          <div className="overflow-y-auto max-h-[60vh]">
            <div className="grid gap-4">
              {keywords.map((keyword, index) => (
                <div key={index} className="border border-gray-200 rounded-lg p-6 hover:shadow-md transition-shadow">
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex-1">
                      <h3 className="text-lg font-semibold text-gray-900 mb-2">{keyword.keyword}</h3>
                      <div className="flex items-center space-x-4">
                        <div className="flex items-center space-x-2">
                          <span className="text-sm text-gray-600">Volume:</span>
                          <span className="font-medium">{keyword.volume.toLocaleString()}</span>
                        </div>
                        <div className="flex items-center space-x-2">
                          <span className="text-sm text-gray-600">Trend:</span>
                          <span className="text-xl">{getTrendIcon(keyword.trend)}</span>
                        </div>
                      </div>
                    </div>
                    
                    <div className="flex space-x-2">
                      <div className={`px-3 py-1 rounded-full text-xs font-medium ${getDifficultyColor(keyword.difficulty)}`}>
                        Difficulty: {keyword.difficulty}
                      </div>
                      <div className={`px-3 py-1 rounded-full text-xs font-medium ${getCompetitionColor(keyword.competition)}`}>
                        {keyword.competition.toUpperCase()}
                      </div>
                    </div>
                  </div>

                  {/* Progress Bar for Difficulty */}
                  <div className="mb-4">
                    <div className="flex items-center justify-between mb-1">
                      <span className="text-sm text-gray-600">SEO Difficulty</span>
                      <span className="text-sm font-medium">{keyword.difficulty}/100</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className={`h-2 rounded-full ${
                          keyword.difficulty <= 30 ? 'bg-green-500' : 
                          keyword.difficulty <= 70 ? 'bg-yellow-500' : 'bg-red-500'
                        }`}
                        style={{ width: `${keyword.difficulty}%` }}
                      ></div>
                    </div>
                  </div>

                  {/* Related Keywords */}
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Related Keywords:</h4>
                    <div className="flex flex-wrap gap-2">
                      {keyword.suggestions.map((suggestion, idx) => (
                        <button
                          key={idx}
                          className="bg-blue-50 text-blue-700 px-3 py-1 rounded-full text-xs hover:bg-blue-100 transition-colors"
                          onClick={() => setSearchTerm(suggestion)}
                        >
                          {suggestion}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Action Buttons */}
          <div className="mt-6 flex space-x-3">
            <button className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-lg text-sm font-medium">
              📊 Export Data
            </button>
            <button className="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-lg text-sm font-medium">
              🎯 Track Keywords
            </button>
            <button className="bg-orange-600 hover:bg-orange-700 text-white px-4 py-2 rounded-lg text-sm font-medium">
              🔄 Bulk Research
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}