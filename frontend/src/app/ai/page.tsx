'use client'

import { useState } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { Badge } from '@/components/ui/badge'
import {
  Zap,
  RefreshCw,
  Wand2,
  Target,
  TrendingUp,
  MessageCircle,
  Hash,
  Image,
  Play,
  CheckCircle,
  Clock,
  AlertCircle,
  Eye,
  ThumbsUp,
  Share2,
  Download,
  Copy,
  Sparkles
} from 'lucide-react'

interface OptimizationResult {
  type: 'title' | 'description' | 'tags' | 'thumbnail'
  original: string
  optimized: string
  score: number
  improvements: string[]
  reasoning: string
}

interface AITool {
  id: string
  name: string
  description: string
  icon: React.ElementType
  category: string
  estimatedTime: string
  difficulty: 'Easy' | 'Medium' | 'Advanced'
}

export default function AIToolsPage() {
  const [activeTab, setActiveTab] = useState('optimize')
  const [isOptimizing, setIsOptimizing] = useState(false)
  const [optimizationResults, setOptimizationResults] = useState<OptimizationResult[]>([])

  // Input states
  const [videoTitle, setVideoTitle] = useState('')
  const [videoDescription, setVideoDescription] = useState('')
  const [videoTags, setVideoTags] = useState('')
  const [targetKeywords, setTargetKeywords] = useState('')

  const aiTools: AITool[] = [
    {
      id: 'title-generator',
      name: 'AI Title Generator',
      description: 'Generate high-performing titles that increase click-through rates',
      icon: Target,
      category: 'Content',
      estimatedTime: '30s',
      difficulty: 'Easy'
    },
    {
      id: 'tag-optimizer',
      name: 'Smart Tag Optimizer',
      description: 'Optimize tags for maximum discoverability and SEO impact',
      icon: Hash,
      category: 'SEO',
      estimatedTime: '45s',
      difficulty: 'Easy'
    },
    {
      id: 'thumbnail-ai',
      name: 'Thumbnail AI',
      description: 'AI-powered thumbnail analysis and suggestions',
      icon: Image,
      category: 'Design',
      estimatedTime: '2m',
      difficulty: 'Medium'
    },
    {
      id: 'description-writer',
      name: 'Description Writer',
      description: 'Craft compelling descriptions that boost engagement and SEO',
      icon: MessageCircle,
      category: 'Content',
      estimatedTime: '1m',
      difficulty: 'Easy'
    },
    {
      id: 'competitor-analysis',
      name: 'Competitor Intelligence',
      description: 'Analyze top-performing content in your niche',
      icon: TrendingUp,
      category: 'Analytics',
      estimatedTime: '3m',
      difficulty: 'Advanced'
    },
    {
      id: 'trending-topics',
      name: 'Trending Topics AI',
      description: 'Discover viral content opportunities in real-time',
      icon: Sparkles,
      category: 'Research',
      estimatedTime: '1m',
      difficulty: 'Medium'
    }
  ]

  const runOptimization = async () => {
    if (!videoTitle && !videoDescription && !videoTags) {
      alert('Please enter at least a title, description, or tags to optimize')
      return
    }

    setIsOptimizing(true)
    setOptimizationResults([])

    try {
      // Simulate AI processing with realistic delay
      await new Promise(resolve => setTimeout(resolve, 3000))

      const results: OptimizationResult[] = []

      if (videoTitle) {
        results.push({
          type: 'title',
          original: videoTitle,
          optimized: `${videoTitle.split(' ').slice(0, 3).join(' ')} - Ultimate Guide | Proven Tips That Actually Work!`,
          score: 92,
          improvements: [
            'Added emotional triggers',
            'Included power words',
            'Optimized for CTR',
            'Added urgency elements'
          ],
          reasoning: 'The optimized title includes emotional triggers and power words that typically increase click-through rates by 35-50%.'
        })
      }

      if (videoDescription) {
        const optimizedDesc = `🚀 ${videoDescription}

📊 What You'll Learn:
• Key strategies that work in 2024
• Step-by-step implementation guide
• Common mistakes to avoid
• Pro tips from industry experts

⏰ Timestamps:
0:00 Introduction
2:30 Main content starts
5:45 Advanced techniques
8:15 Common mistakes
10:30 Final thoughts

🔗 Resources mentioned:
• Free guide: [link]
• Tools I recommend: [link]
• Join our community: [link]

👆 LIKE this video if it helped you!
💬 COMMENT your biggest takeaway
🔔 SUBSCRIBE for more content like this

#YourNiche #Tutorial #2024`

        results.push({
          type: 'description',
          original: videoDescription,
          optimized: optimizedDesc,
          score: 88,
          improvements: [
            'Added timestamps for better UX',
            'Included call-to-actions',
            'Added relevant hashtags',
            'Structured with bullet points',
            'Added social proof elements'
          ],
          reasoning: 'The optimized description improves watch time, engagement, and SEO through structured content and clear CTAs.'
        })
      }

      if (videoTags) {
        const baseTags = videoTags.split(',').map(tag => tag.trim())
        const optimizedTags = [
          ...baseTags,
          `${baseTags[0]} tutorial`,
          `${baseTags[0]} 2024`,
          `how to ${baseTags[0]}`,
          `${baseTags[0]} tips`,
          `${baseTags[0]} guide`,
          `${baseTags[0]} for beginners`,
          `best ${baseTags[0]}`,
          `${baseTags[0]} explained`
        ].join(', ')

        results.push({
          type: 'tags',
          original: videoTags,
          optimized: optimizedTags,
          score: 85,
          improvements: [
            'Added long-tail variations',
            'Included year-specific tags',
            'Added beginner-friendly tags',
            'Optimized for search volume'
          ],
          reasoning: 'The optimized tags target both broad and specific search queries, improving discoverability.'
        })
      }

      setOptimizationResults(results)
    } catch (error) {
      console.error('Optimization error:', error)
    } finally {
      setIsOptimizing(false)
    }
  }

  const copyToClipboard = (text: string) => {
    navigator.clipboard.writeText(text)
    alert('Copied to clipboard!')
  }

  const getScoreColor = (score: number) => {
    if (score >= 90) return 'text-green-600'
    if (score >= 80) return 'text-blue-600'
    if (score >= 70) return 'text-yellow-600'
    return 'text-red-600'
  }

  const getScoreBg = (score: number) => {
    if (score >= 90) return 'bg-green-100'
    if (score >= 80) return 'bg-blue-100'
    if (score >= 70) return 'bg-yellow-100'
    return 'bg-red-100'
  }

  return (
    <div className="min-h-screen bg-gray-50 ml-64">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="py-6">
            <h1 className="text-3xl font-bold text-gray-900 mb-2">AI-Powered Tools</h1>
            <p className="text-gray-600">Supercharge your YouTube content with advanced AI optimization</p>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Tabs */}
        <div className="bg-white rounded-lg shadow-sm border mb-8">
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8 px-6">
              {[
                { id: 'optimize', name: 'Content Optimizer', icon: Zap },
                { id: 'tools', name: 'AI Tool Suite', icon: Wand2 },
                { id: 'results', name: 'Optimization Results', icon: TrendingUp }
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
            {activeTab === 'optimize' && (
              <div className="space-y-6">
                <div className="text-center">
                  <Zap className="mx-auto h-12 w-12 text-blue-600 mb-4" />
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">AI Content Optimizer</h3>
                  <p className="text-gray-600 max-w-2xl mx-auto">
                    Let our AI analyze and optimize your video content for maximum performance.
                    Enter your content below and get instant, actionable improvements.
                  </p>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  <Card>
                    <CardHeader>
                      <CardTitle className="text-sm font-medium text-gray-700">Video Title</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <Input
                        placeholder="Enter your video title..."
                        value={videoTitle}
                        onChange={(e) => setVideoTitle(e.target.value)}
                        className="mb-2"
                      />
                      <p className="text-xs text-gray-500">
                        AI will optimize for CTR, emotional triggers, and search ranking
                      </p>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader>
                      <CardTitle className="text-sm font-medium text-gray-700">Target Keywords</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <Input
                        placeholder="main keyword, secondary keyword..."
                        value={targetKeywords}
                        onChange={(e) => setTargetKeywords(e.target.value)}
                        className="mb-2"
                      />
                      <p className="text-xs text-gray-500">
                        Help AI understand your content focus for better optimization
                      </p>
                    </CardContent>
                  </Card>

                  <Card className="lg:col-span-2">
                    <CardHeader>
                      <CardTitle className="text-sm font-medium text-gray-700">Video Description</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <Textarea
                        placeholder="Enter your video description..."
                        value={videoDescription}
                        onChange={(e) => setVideoDescription(e.target.value)}
                        rows={4}
                        className="mb-2"
                      />
                      <p className="text-xs text-gray-500">
                        AI will add timestamps, CTAs, and SEO optimization
                      </p>
                    </CardContent>
                  </Card>

                  <Card className="lg:col-span-2">
                    <CardHeader>
                      <CardTitle className="text-sm font-medium text-gray-700">Tags</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <Input
                        placeholder="tag1, tag2, tag3..."
                        value={videoTags}
                        onChange={(e) => setVideoTags(e.target.value)}
                        className="mb-2"
                      />
                      <p className="text-xs text-gray-500">
                        AI will expand and optimize your tags for maximum discoverability
                      </p>
                    </CardContent>
                  </Card>
                </div>

                <div className="text-center">
                  <Button
                    onClick={runOptimization}
                    disabled={isOptimizing || (!videoTitle && !videoDescription && !videoTags)}
                    size="lg"
                    className="px-8"
                  >
                    {isOptimizing ? (
                      <>
                        <RefreshCw className="w-4 h-4 mr-2 animate-spin" />
                        Optimizing with AI...
                      </>
                    ) : (
                      <>
                        <Zap className="w-4 h-4 mr-2" />
                        Run AI Optimization
                      </>
                    )}
                  </Button>
                </div>
              </div>
            )}

            {activeTab === 'tools' && (
              <div className="space-y-6">
                <div className="text-center">
                  <Wand2 className="mx-auto h-12 w-12 text-purple-600 mb-4" />
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">AI Tool Suite</h3>
                  <p className="text-gray-600 max-w-2xl mx-auto">
                    Access our comprehensive collection of AI-powered tools to enhance every aspect of your YouTube content creation.
                  </p>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {aiTools.map((tool) => (
                    <Card key={tool.id} className="hover:shadow-lg transition-shadow cursor-pointer">
                      <CardContent className="p-6">
                        <div className="flex items-start justify-between mb-4">
                          <div className="p-2 bg-blue-50 rounded-lg">
                            <tool.icon className="h-6 w-6 text-blue-600" />
                          </div>
                          <Badge variant="secondary" className="text-xs">
                            {tool.estimatedTime}
                          </Badge>
                        </div>

                        <h4 className="font-semibold text-gray-900 mb-2">{tool.name}</h4>
                        <p className="text-gray-600 text-sm mb-4">{tool.description}</p>

                        <div className="flex items-center justify-between">
                          <div className="flex items-center space-x-2">
                            <Badge variant="outline" className="text-xs">
                              {tool.category}
                            </Badge>
                            <Badge
                              variant={tool.difficulty === 'Easy' ? 'default' : tool.difficulty === 'Medium' ? 'secondary' : 'destructive'}
                              className="text-xs"
                            >
                              {tool.difficulty}
                            </Badge>
                          </div>
                          <Button size="sm" variant="outline">
                            Launch
                          </Button>
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            )}

            {activeTab === 'results' && (
              <div className="space-y-6">
                {optimizationResults.length === 0 ? (
                  <div className="text-center py-12">
                    <TrendingUp className="mx-auto h-12 w-12 text-gray-400 mb-4" />
                    <h3 className="text-lg font-semibold text-gray-900 mb-2">No Optimization Results Yet</h3>
                    <p className="text-gray-600 max-w-md mx-auto">
                      Run the AI optimizer on your content to see detailed results and recommendations here.
                    </p>
                    <Button
                      onClick={() => setActiveTab('optimize')}
                      className="mt-4"
                      variant="outline"
                    >
                      Start Optimizing
                    </Button>
                  </div>
                ) : (
                  <div className="space-y-6">
                    <div className="text-center">
                      <CheckCircle className="mx-auto h-12 w-12 text-green-600 mb-4" />
                      <h3 className="text-lg font-semibold text-gray-900 mb-2">Optimization Complete!</h3>
                      <p className="text-gray-600">
                        Your content has been optimized. Review the results below and apply the changes.
                      </p>
                    </div>

                    {optimizationResults.map((result, index) => (
                      <Card key={index} className="border-l-4 border-l-blue-500">
                        <CardHeader>
                          <div className="flex items-center justify-between">
                            <CardTitle className="flex items-center space-x-2">
                              {result.type === 'title' && <Target className="h-5 w-5 text-blue-600" />}
                              {result.type === 'description' && <MessageCircle className="h-5 w-5 text-blue-600" />}
                              {result.type === 'tags' && <Hash className="h-5 w-5 text-blue-600" />}
                              {result.type === 'thumbnail' && <Image className="h-5 w-5 text-blue-600" />}
                              <span className="capitalize">{result.type} Optimization</span>
                            </CardTitle>
                            <div className={`px-3 py-1 rounded-full text-sm font-medium ${getScoreBg(result.score)} ${getScoreColor(result.score)}`}>
                              Score: {result.score}/100
                            </div>
                          </div>
                        </CardHeader>
                        <CardContent className="space-y-4">
                          <div>
                            <h5 className="font-medium text-gray-900 mb-2">Original:</h5>
                            <div className="bg-gray-50 p-3 rounded-lg text-sm text-gray-700">
                              {result.original}
                            </div>
                          </div>

                          <div>
                            <div className="flex items-center justify-between mb-2">
                              <h5 className="font-medium text-gray-900">Optimized:</h5>
                              <Button
                                size="sm"
                                variant="outline"
                                onClick={() => copyToClipboard(result.optimized)}
                              >
                                <Copy className="h-4 w-4 mr-1" />
                                Copy
                              </Button>
                            </div>
                            <div className="bg-blue-50 p-3 rounded-lg text-sm text-gray-900 border border-blue-200">
                              {result.optimized}
                            </div>
                          </div>

                          <div>
                            <h5 className="font-medium text-gray-900 mb-2">Key Improvements:</h5>
                            <ul className="space-y-1">
                              {result.improvements.map((improvement, idx) => (
                                <li key={idx} className="flex items-center space-x-2 text-sm text-gray-600">
                                  <CheckCircle className="h-4 w-4 text-green-500 flex-shrink-0" />
                                  <span>{improvement}</span>
                                </li>
                              ))}
                            </ul>
                          </div>

                          <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-3">
                            <div className="flex items-start space-x-2">
                              <AlertCircle className="h-4 w-4 text-yellow-600 mt-0.5 flex-shrink-0" />
                              <div>
                                <h6 className="font-medium text-yellow-900 text-sm">AI Reasoning:</h6>
                                <p className="text-yellow-800 text-sm">{result.reasoning}</p>
                              </div>
                            </div>
                          </div>
                        </CardContent>
                      </Card>
                    ))}

                    <div className="text-center">
                      <Button onClick={() => setActiveTab('optimize')} variant="outline">
                        Optimize More Content
                      </Button>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}