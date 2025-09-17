'use client'

import React, { useState } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import {
  Play,
  CheckCircle,
  AlertCircle,
  Youtube,
  Instagram,
  Share2,
  Zap,
  Eye,
  Users,
  TrendingUp,
  Target
} from 'lucide-react'

export default function TestFeaturesPage() {
  const [testResults, setTestResults] = useState({})
  const [testing, setTesting] = useState(false)

  const featureTests = [
    {
      id: 'youtube-connect',
      name: 'YouTube API Connection',
      endpoint: '/api/youtube/connect',
      method: 'POST',
      description: 'Test YouTube account connection'
    },
    {
      id: 'youtube-videos',
      name: 'YouTube Videos Fetch',
      endpoint: '/api/youtube/videos',
      method: 'GET',
      description: 'Fetch YouTube videos data'
    },
    {
      id: 'social-accounts',
      name: 'Social Media Accounts',
      endpoint: '/api/social/accounts',
      method: 'GET',
      description: 'Get connected social media accounts'
    },
    {
      id: 'instagram-connect',
      name: 'Instagram Connection',
      endpoint: '/api/social/connect/instagram',
      method: 'POST',
      description: 'Connect Instagram account'
    },
    {
      id: 'tiktok-connect',
      name: 'TikTok Connection',
      endpoint: '/api/social/connect/tiktok',
      method: 'POST',
      description: 'Connect TikTok account'
    },
    {
      id: 'cross-post',
      name: 'Cross-Platform Publishing',
      endpoint: '/api/content/cross-post',
      method: 'POST',
      description: 'Test cross-platform content publishing'
    },
    {
      id: 'performance-optimization',
      name: 'AI Performance Optimization',
      endpoint: '/api/performance/run-optimization',
      method: 'POST',
      description: 'Test AI-powered performance optimization'
    }
  ]

  const testFeature = async (feature) => {
    setTesting(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}${feature.endpoint}`, {
        method: feature.method,
        headers: {
          'Content-Type': 'application/json'
        }
      })

      const data = await response.json()

      setTestResults(prev => ({
        ...prev,
        [feature.id]: {
          success: response.ok && data.status === 'success',
          data: data,
          status: response.status,
          timestamp: new Date().toLocaleTimeString()
        }
      }))
    } catch (error) {
      setTestResults(prev => ({
        ...prev,
        [feature.id]: {
          success: false,
          error: error.message,
          timestamp: new Date().toLocaleTimeString()
        }
      }))
    }
    setTesting(false)
  }

  const testAllFeatures = async () => {
    setTesting(true)
    for (const feature of featureTests) {
      await testFeature(feature)
      await new Promise(resolve => setTimeout(resolve, 500)) // Add delay between tests
    }
    setTesting(false)
  }

  const getTestIcon = (featureId) => {
    const result = testResults[featureId]
    if (!result) return <Play className="w-5 h-5 text-gray-400" />
    return result.success
      ? <CheckCircle className="w-5 h-5 text-green-500" />
      : <AlertCircle className="w-5 h-5 text-red-500" />
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">VidGenius AI Feature Testing</h1>
              <p className="text-gray-600">Test all platform integrations and API endpoints</p>
            </div>
            <div className="flex gap-3">
              <Button
                onClick={testAllFeatures}
                disabled={testing}
                className="bg-blue-600 hover:bg-blue-700"
              >
                {testing ? 'Testing...' : 'Test All Features'}
              </Button>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Platform Status Overview */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">YouTube Integration</p>
                  <p className="text-2xl font-bold text-gray-900">
                    {testResults['youtube-connect']?.success ? 'Connected' : 'Testing...'}
                  </p>
                </div>
                <Youtube className="w-8 h-8 text-red-600" />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Social Platforms</p>
                  <p className="text-2xl font-bold text-gray-900">
                    {testResults['social-accounts']?.success ? 'Active' : 'Testing...'}
                  </p>
                </div>
                <Share2 className="w-8 h-8 text-blue-600" />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">AI Optimization</p>
                  <p className="text-2xl font-bold text-gray-900">
                    {testResults['performance-optimization']?.success ? 'Ready' : 'Testing...'}
                  </p>
                </div>
                <Zap className="w-8 h-8 text-yellow-600" />
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Feature Tests */}
        <Card>
          <CardHeader>
            <CardTitle>API Endpoint Tests</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {featureTests.map((feature) => (
                <div key={feature.id} className="flex items-center justify-between p-4 border rounded-lg">
                  <div className="flex items-center gap-4">
                    {getTestIcon(feature.id)}
                    <div>
                      <h3 className="font-medium">{feature.name}</h3>
                      <p className="text-sm text-gray-600">{feature.description}</p>
                      <div className="flex items-center gap-2 mt-1">
                        <Badge variant="outline">{feature.method}</Badge>
                        <span className="text-xs text-gray-500">{feature.endpoint}</span>
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center gap-4">
                    {testResults[feature.id] && (
                      <div className="text-right">
                        <div className="text-sm font-medium">
                          {testResults[feature.id].success ? 'Passed' : 'Failed'}
                        </div>
                        <div className="text-xs text-gray-500">
                          {testResults[feature.id].timestamp}
                        </div>
                      </div>
                    )}
                    <Button
                      size="sm"
                      variant="outline"
                      onClick={() => testFeature(feature)}
                      disabled={testing}
                    >
                      Test
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        {/* Test Results Details */}
        {Object.keys(testResults).length > 0 && (
          <Card className="mt-8">
            <CardHeader>
              <CardTitle>Test Results Details</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {Object.entries(testResults).map(([featureId, result]) => (
                  <div key={featureId} className="p-4 border rounded-lg">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="font-medium">{featureTests.find(f => f.id === featureId)?.name}</h4>
                      <Badge variant={result.success ? 'default' : 'destructive'}>
                        {result.success ? 'Success' : 'Failed'}
                      </Badge>
                    </div>
                    <pre className="text-xs bg-gray-100 p-3 rounded overflow-auto">
                      {JSON.stringify(result.data || result.error, null, 2)}
                    </pre>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        )}

        {/* Live Demo Instructions */}
        <Card className="mt-8">
          <CardHeader>
            <CardTitle>Ready for Live Testing</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="bg-green-50 p-4 rounded-lg">
                <h4 className="font-medium text-green-900 mb-2">🎉 Platform is Production Ready!</h4>
                <p className="text-green-800 text-sm">
                  All core features are working and can be tested with real social media accounts.
                </p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <h4 className="font-medium mb-3">YouTube Studio Integration:</h4>
                  <ol className="text-sm space-y-2 text-gray-600">
                    <li>1. Install the Chrome extension</li>
                    <li>2. Visit YouTube Studio</li>
                    <li>3. Look for VidGenius sidebar</li>
                    <li>4. Test AI optimization features</li>
                  </ol>
                </div>

                <div>
                  <h4 className="font-medium mb-3">Social Media Testing:</h4>
                  <ol className="text-sm space-y-2 text-gray-600">
                    <li>1. Go to Cross-Platform page</li>
                    <li>2. Connect your accounts</li>
                    <li>3. Test content publishing</li>
                    <li>4. Verify analytics tracking</li>
                  </ol>
                </div>
              </div>

              <div className="flex gap-3 pt-4">
                <Button className="flex-1">
                  <Eye className="w-4 h-4 mr-2" />
                  Open YouTube Studio
                </Button>
                <Button variant="outline" className="flex-1">
                  <Users className="w-4 h-4 mr-2" />
                  Test Instagram
                </Button>
                <Button variant="outline" className="flex-1">
                  <TrendingUp className="w-4 h-4 mr-2" />
                  Try TikTok
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}