'use client'

import React, { useState, useEffect } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Search, TrendingUp, Eye, Target, Download, RefreshCw, ArrowUp, ArrowDown, Minus, Filter, Star, Clock } from 'lucide-react'

interface KeywordData {
  keyword: string
  searchVolume: number
  competition: string
  competitionScore: number
  trend: 'up' | 'down' | 'stable'
  cpc: number
  difficulty: number
  opportunity: number
  relatedKeywords: string[]
  tags: string[]
}

interface VideoSuggestion {
  title: string
  score: number
  reasoning: string
  estimatedViews: string
}

export default function KeywordsPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [keywords, setKeywords] = useState<KeywordData[]>([])
  const [loading, setLoading] = useState(false)
  const [selectedKeyword, setSelectedKeyword] = useState<KeywordData | null>(null)
  const [videoSuggestions, setVideoSuggestions] = useState<VideoSuggestion[]>([])
  const [activeTab, setActiveTab] = useState('research')

  useEffect(() => {
    loadDemoKeywords()
  }, [])

  const loadDemoKeywords = () => {
    const demoKeywords: KeywordData[] = [
      {
        keyword: 'kids educational videos',
        searchVolume: 450000,
        competition: 'Medium',
        competitionScore: 65,
        trend: 'up',
        cpc: 0.85,
        difficulty: 58,
        opportunity: 85,
        relatedKeywords: ['educational videos for children', 'learning videos for kids', 'kids learning activities'],
        tags: ['education', 'children', 'learning']
      },
      {
        keyword: 'nursery rhymes',
        searchVolume: 820000,
        competition: 'High',
        competitionScore: 78,
        trend: 'stable',
        cpc: 1.20,
        difficulty: 72,
        opportunity: 65,
        relatedKeywords: ['kids songs', 'children nursery rhymes', 'baby songs'],
        tags: ['nursery', 'songs', 'children']
      },
      {
        keyword: 'alphabet songs for kids',
        searchVolume: 280000,
        competition: 'Medium',
        competitionScore: 55,
        trend: 'up',
        cpc: 0.75,
        difficulty: 45,
        opportunity: 90,
        relatedKeywords: ['ABC songs', 'letter learning', 'phonics for kids'],
        tags: ['alphabet', 'education', 'songs']
      },
      {
        keyword: 'kids bedtime stories',
        searchVolume: 350000,
        competition: 'Low',
        competitionScore: 35,
        trend: 'up',
        cpc: 0.60,
        difficulty: 30,
        opportunity: 95,
        relatedKeywords: ['bedtime stories for children', 'sleep stories', 'goodnight stories'],
        tags: ['bedtime', 'stories', 'sleep']
      },
      {
        keyword: 'kids yoga',
        searchVolume: 120000,
        competition: 'Low',
        competitionScore: 25,
        trend: 'up',
        cpc: 0.45,
        difficulty: 20,
        opportunity: 98,
        relatedKeywords: ['children yoga', 'kids exercise', 'mindfulness for kids'],
        tags: ['yoga', 'exercise', 'wellness']
      }
    ]
    setKeywords(demoKeywords)
  }

  const searchKeywords = async () => {
    if (!searchTerm.trim()) return

    setLoading(true)
    try {
      await new Promise(resolve => setTimeout(resolve, 1500))

      const newKeywords: KeywordData[] = [
        {
          keyword: searchTerm,
          searchVolume: Math.floor(Math.random() * 500000) + 50000,
          competition: ['Low', 'Medium', 'High'][Math.floor(Math.random() * 3)],
          competitionScore: Math.floor(Math.random() * 50) + 25,
          trend: ['up', 'down', 'stable'][Math.floor(Math.random() * 3)] as 'up' | 'down' | 'stable',
          cpc: Math.round((Math.random() * 2 + 0.3) * 100) / 100,
          difficulty: Math.floor(Math.random() * 60) + 20,
          opportunity: Math.floor(Math.random() * 30) + 70,
          relatedKeywords: [
            `${searchTerm} tutorial`,
            `best ${searchTerm}`,
            `${searchTerm} for beginners`,
            `how to ${searchTerm}`
          ],
          tags: searchTerm.split(' ').slice(0, 3)
        },
        ...keywords.filter(k =>
          k.keyword.toLowerCase().includes(searchTerm.toLowerCase()) ||
          searchTerm.toLowerCase().includes(k.keyword.toLowerCase())
        )
      ]

      setKeywords(newKeywords)
    } catch (error) {
      console.error('Error searching keywords:', error)
    } finally {
      setLoading(false)
    }
  }

  const analyzeKeyword = (keyword: KeywordData) => {
    setSelectedKeyword(keyword)
    setActiveTab('analysis')

    const suggestions: VideoSuggestion[] = [
      {
        title: `Ultimate Guide to ${keyword.keyword} - Complete Tutorial`,
        score: 92,
        reasoning: 'High search volume with moderate competition',
        estimatedViews: '150K-300K'
      },
      {
        title: `${keyword.keyword} for Beginners - Step by Step`,
        score: 88,
        reasoning: 'Great for capturing beginner audience',
        estimatedViews: '80K-150K'
      },
      {
        title: `Top 10 ${keyword.keyword} Tips You Need to Know`,
        score: 85,
        reasoning: 'List format performs well',
        estimatedViews: '100K-200K'
      },
      {
        title: `${keyword.keyword} Mistakes to Avoid`,
        score: 82,
        reasoning: 'Problem-solving content gets good engagement',
        estimatedViews: '60K-120K'
      }
    ]

    setVideoSuggestions(suggestions)
  }

  const getTrendIcon = (trend: string) => {
    switch (trend) {
      case 'up': return <ArrowUp className="h-4 w-4 text-green-600" />
      case 'down': return <ArrowDown className="h-4 w-4 text-red-600" />
      default: return <Minus className="h-4 w-4 text-gray-600" />
    }
  }

  const getCompetitionColor = (competition: string) => {
    switch (competition) {
      case 'Low': return 'bg-green-100 text-green-800'
      case 'Medium': return 'bg-yellow-100 text-yellow-800'
      case 'High': return 'bg-red-100 text-red-800'
      default: return 'bg-gray-100 text-gray-800'
    }
  }

  const getOpportunityColor = (opportunity: number) => {
    if (opportunity >= 80) return 'text-green-600'
    if (opportunity >= 60) return 'text-yellow-600'
    return 'text-red-600'
  }

  return (
    <div className="min-h-screen bg-gray-50 ml-64">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="py-6">
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Keyword Research</h1>
            <p className="text-gray-600">Discover high-impact keywords to boost your video performance</p>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Search Section */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center space-x-2">
              <Search className="h-5 w-5" />
              <span>Keyword Research Tool</span>
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex space-x-4">
              <div className="flex-1">
                <Input
                  placeholder="Enter keywords, topics, or video ideas..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && searchKeywords()}
                  className="text-lg"
                />
              </div>
              <Button
                onClick={searchKeywords}
                disabled={loading || !searchTerm.trim()}
                size="lg"
              >
                {loading ? (
                  <RefreshCw className="h-4 w-4 mr-2 animate-spin" />
                ) : (
                  <Search className="h-4 w-4 mr-2" />
                )}
                Search
              </Button>
            </div>
            <div className="flex flex-wrap gap-2 mt-4">
              <span className="text-sm text-gray-600">Suggested:</span>
              {['kids education', 'nursery rhymes', 'learning videos', 'children songs'].map((suggestion) => (
                <Badge
                  key={suggestion}
                  variant="secondary"
                  className="cursor-pointer hover:bg-blue-100"
                  onClick={() => {
                    setSearchTerm(suggestion)
                    setTimeout(() => searchKeywords(), 100)
                  }}
                >
                  {suggestion}
                </Badge>
              ))}
            </div>
          </CardContent>
        </Card>

        {/* Tabs */}
        <div className="bg-white rounded-lg shadow-sm border mb-8">
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8 px-6">
              {[
                { id: 'research', name: 'Keyword Research', icon: Search },
                { id: 'analysis', name: 'Keyword Analysis', icon: Target },
                { id: 'suggestions', name: 'Video Ideas', icon: Star }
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
            {activeTab === 'research' && (
              <div className="space-y-6">
                <div className="flex items-center justify-between">
                  <h3 className="text-lg font-semibold text-gray-900">Keyword Results ({keywords.length})</h3>
                  <div className="flex items-center space-x-2">
                    <Button variant="outline" size="sm">
                      <Filter className="h-4 w-4 mr-2" />
                      Filter
                    </Button>
                    <Button variant="outline" size="sm">
                      <Download className="h-4 w-4 mr-2" />
                      Export
                    </Button>
                  </div>
                </div>

                {loading ? (
                  <div className="text-center py-8">
                    <RefreshCw className="h-8 w-8 animate-spin mx-auto mb-4 text-blue-600" />
                    <p className="text-gray-600">Analyzing keywords...</p>
                  </div>
                ) : (
                  <div className="overflow-x-auto">
                    <table className="w-full border-collapse">
                      <thead>
                        <tr className="border-b border-gray-200">
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Keyword</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Search Volume</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Competition</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Trend</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Difficulty</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Opportunity</th>
                          <th className="text-left py-3 px-4 font-medium text-gray-900">Actions</th>
                        </tr>
                      </thead>
                      <tbody>
                        {keywords.map((keyword, index) => (
                          <tr key={index} className="border-b border-gray-100 hover:bg-gray-50">
                            <td className="py-3 px-4">
                              <div className="flex flex-col">
                                <span className="font-medium text-gray-900">{keyword.keyword}</span>
                                <div className="flex flex-wrap gap-1 mt-1">
                                  {keyword.tags.map((tag) => (
                                    <Badge key={tag} variant="outline" className="text-xs">
                                      {tag}
                                    </Badge>
                                  ))}
                                </div>
                              </div>
                            </td>
                            <td className="py-3 px-4 text-gray-900">
                              {keyword.searchVolume.toLocaleString()}
                            </td>
                            <td className="py-3 px-4">
                              <Badge className={getCompetitionColor(keyword.competition)}>
                                {keyword.competition}
                              </Badge>
                            </td>
                            <td className="py-3 px-4">
                              {getTrendIcon(keyword.trend)}
                            </td>
                            <td className="py-3 px-4">
                              <div className="flex items-center space-x-2">
                                <div className="w-12 bg-gray-200 rounded-full h-2">
                                  <div
                                    className="bg-blue-600 h-2 rounded-full"
                                    style={{ width: `${keyword.difficulty}%` }}
                                  ></div>
                                </div>
                                <span className="text-sm text-gray-600">{keyword.difficulty}</span>
                              </div>
                            </td>
                            <td className="py-3 px-4">
                              <span className={`font-medium ${getOpportunityColor(keyword.opportunity)}`}>
                                {keyword.opportunity}%
                              </span>
                            </td>
                            <td className="py-3 px-4">
                              <Button
                                size="sm"
                                variant="outline"
                                onClick={() => analyzeKeyword(keyword)}
                              >
                                Analyze
                              </Button>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </div>
            )}

            {activeTab === 'analysis' && selectedKeyword && (
              <div className="space-y-6">
                <div className="flex items-center justify-between">
                  <h3 className="text-lg font-semibold text-gray-900">
                    Analysis: "{selectedKeyword.keyword}"
                  </h3>
                  <Badge className={getCompetitionColor(selectedKeyword.competition)}>
                    {selectedKeyword.competition} Competition
                  </Badge>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-gray-600">Search Volume</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold text-gray-900">
                        {selectedKeyword.searchVolume.toLocaleString()}
                      </div>
                      <p className="text-xs text-gray-500 mt-1">Monthly searches</p>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-gray-600">SEO Difficulty</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold text-gray-900">{selectedKeyword.difficulty}</div>
                      <div className="w-full bg-gray-200 rounded-full h-2 mt-2">
                        <div
                          className="bg-blue-600 h-2 rounded-full"
                          style={{ width: `${selectedKeyword.difficulty}%` }}
                        ></div>
                      </div>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-gray-600">Opportunity Score</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className={`text-2xl font-bold ${getOpportunityColor(selectedKeyword.opportunity)}`}>
                        {selectedKeyword.opportunity}%
                      </div>
                      <p className="text-xs text-gray-500 mt-1">Ranking potential</p>
                    </CardContent>
                  </Card>
                </div>

                <Card>
                  <CardHeader>
                    <CardTitle>Related Keywords</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {selectedKeyword.relatedKeywords.map((related) => (
                        <Badge key={related} variant="secondary" className="cursor-pointer hover:bg-blue-100">
                          {related}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              </div>
            )}

            {activeTab === 'suggestions' && videoSuggestions.length > 0 && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">
                  Video Ideas for "{selectedKeyword?.keyword}"
                </h3>

                <div className="space-y-4">
                  {videoSuggestions.map((suggestion, index) => (
                    <Card key={index} className="hover:shadow-md transition-shadow">
                      <CardContent className="p-6">
                        <div className="flex items-start justify-between">
                          <div className="flex-1">
                            <h4 className="font-semibold text-gray-900 mb-2">{suggestion.title}</h4>
                            <p className="text-gray-600 text-sm mb-3">{suggestion.reasoning}</p>
                            <div className="flex items-center space-x-4 text-sm">
                              <div className="flex items-center space-x-1">
                                <Eye className="h-4 w-4 text-gray-500" />
                                <span className="text-gray-600">Est. {suggestion.estimatedViews} views</span>
                              </div>
                              <div className="flex items-center space-x-1">
                                <Star className="h-4 w-4 text-yellow-500" />
                                <span className="text-gray-600">Score: {suggestion.score}/100</span>
                              </div>
                            </div>
                          </div>
                          <div className="ml-4">
                            <Button variant="outline" size="sm">
                              Use Title
                            </Button>
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            )}

            {activeTab === 'analysis' && !selectedKeyword && (
              <div className="text-center py-8">
                <Target className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <p className="text-gray-600">Select a keyword from the research tab to analyze</p>
              </div>
            )}

            {activeTab === 'suggestions' && videoSuggestions.length === 0 && (
              <div className="text-center py-8">
                <Star className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <p className="text-gray-600">Analyze a keyword to get video suggestions</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}