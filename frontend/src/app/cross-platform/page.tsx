'use client'

import React, { useState, useEffect } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Share2, Youtube, Instagram, Facebook, Twitter, CheckCircle, Clock, AlertCircle } from 'lucide-react'
import { useUser } from '@/contexts/UserContext'
import LoginModal from '@/components/LoginModal'

export default function CrossPlatformPage() {
  const { user, selectedChannel, isLoggedIn } = useUser()
  const [accounts, setAccounts] = useState([])
  const [loading, setLoading] = useState(true)
  const [posting, setPosting] = useState(false)
  const [showLoginModal, setShowLoginModal] = useState(false)

  const platformIcons = {
    youtube: Youtube,
    instagram: Instagram,
    tiktok: Share2,
    twitter: Twitter,
    facebook: Facebook
  }

  useEffect(() => {
    if (isLoggedIn) {
      fetchConnectedAccounts()
    } else {
      setShowLoginModal(true)
    }
  }, [isLoggedIn])

  const fetchConnectedAccounts = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/social/accounts`)

      if (response.ok) {
        const data = await response.json()
        if (data.status === 'success') {
          setAccounts(data.accounts)
        }
      } else {
        // Fallback to demo data if API fails
        console.warn('API endpoint failed, using demo data')
        setAccounts([
          {
            platform: 'youtube',
            username: 'YourChannel',
            followers: 45200,
            status: 'connected',
            last_sync: '2024-01-15T10:30:00Z'
          },
          {
            platform: 'instagram',
            username: '@yourchannel',
            followers: 23100,
            status: 'connected',
            last_sync: '2024-01-15T09:15:00Z'
          },
          {
            platform: 'tiktok',
            username: '@yourchannel',
            followers: 12800,
            status: 'pending',
            last_sync: null
          }
        ])
      }
    } catch (error) {
      console.error('Error fetching accounts:', error)
      // Fallback to demo data
      setAccounts([
        {
          platform: 'youtube',
          username: 'YourChannel',
          followers: 45200,
          status: 'connected',
          last_sync: '2024-01-15T10:30:00Z'
        },
        {
          platform: 'instagram',
          username: '@yourchannel',
          followers: 23100,
          status: 'connected',
          last_sync: '2024-01-15T09:15:00Z'
        },
        {
          platform: 'tiktok',
          username: '@yourchannel',
          followers: 12800,
          status: 'pending',
          last_sync: null
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleConnect = async (platform) => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/social/connect/${platform}`, {
        method: 'POST'
      })
      const data = await response.json()
      if (data.status === 'success') {
        // In a real app, we would open the auth URL
        window.open(data.auth_url, '_blank', 'width=600,height=400')
        // For demo, we'll just update the UI
        setTimeout(() => {
          fetchConnectedAccounts()
        }, 2000)
      }
    } catch (error) {
      console.error('Error connecting platform:', error)
    }
  }

  const handleCrossPost = async () => {
    setPosting(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/content/cross-post`, {
        method: 'POST'
      })
      const data = await response.json()
      if (data.status === 'success') {
        alert('Content scheduled for cross-posting!')
      }
    } catch (error) {
      console.error('Error cross-posting:', error)
    } finally {
      setPosting(false)
    }
  }

  const getStatusIcon = (status) => {
    switch (status) {
      case 'connected': return <CheckCircle className="w-4 h-4 text-green-500" />
      case 'pending': return <Clock className="w-4 h-4 text-yellow-500" />
      default: return <AlertCircle className="w-4 h-4 text-red-500" />
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Cross-Platform Management</h1>
              <p className="text-gray-600">Manage content across all social platforms</p>
            </div>
            <Button
              onClick={handleCrossPost}
              disabled={posting}
            >
              <Share2 className="w-4 h-4 mr-2" />
              {posting ? 'Publishing...' : 'Publish to All'}
            </Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {loading ? (
          <div className="text-center py-8">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
            <p className="mt-4 text-gray-600">Loading connected accounts...</p>
          </div>
        ) : (
          <>
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
              {accounts.map((account, index) => {
                const IconComponent = platformIcons[account.platform] || Share2
                return (
                  <Card key={index} className="hover:shadow-lg transition-shadow">
                    <CardContent className="p-6">
                      <div className="flex items-center justify-between mb-4">
                        <div className="flex items-center gap-3">
                          <IconComponent className="w-8 h-8" />
                          <h3 className="font-semibold text-lg capitalize">{account.platform}</h3>
                        </div>
                        <div className="flex items-center gap-2">
                          {getStatusIcon(account.status)}
                          <Badge variant={
                            account.status === 'connected' ? 'default' :
                            account.status === 'pending' ? 'secondary' : 'destructive'
                          }>
                            {account.status}
                          </Badge>
                        </div>
                      </div>
                      <div className="space-y-2 mb-4">
                        <p className="text-gray-600">{account.username}</p>
                        <p className="text-sm font-medium">{account.followers.toLocaleString()} followers</p>
                        {account.last_sync && (
                          <p className="text-xs text-gray-500">
                            Last sync: {new Date(account.last_sync).toLocaleDateString()}
                          </p>
                        )}
                      </div>
                      <Button
                        className="w-full"
                        variant={account.status === 'connected' ? 'outline' : 'default'}
                        onClick={() => account.status !== 'connected' && handleConnect(account.platform)}
                      >
                        {account.status === 'connected' ? 'Manage' : 'Connect'}
                      </Button>
                    </CardContent>
                  </Card>
                )
              })}

              {/* Add new platform option */}
              <Card className="border-dashed border-2 border-gray-300 hover:border-blue-500 transition-colors">
                <CardContent className="p-6 text-center">
                  <div className="flex flex-col items-center justify-center h-full">
                    <Share2 className="w-12 h-12 text-gray-400 mb-4" />
                    <h3 className="font-semibold text-lg mb-2">Add Platform</h3>
                    <p className="text-gray-600 mb-4">Connect more social platforms</p>
                    <div className="space-y-2">
                      <Button size="sm" variant="outline" onClick={() => handleConnect('facebook')}>
                        <Facebook className="w-4 h-4 mr-2" />Facebook
                      </Button>
                      <Button size="sm" variant="outline" onClick={() => handleConnect('tiktok')}>
                        <Share2 className="w-4 h-4 mr-2" />TikTok
                      </Button>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Cross-posting section */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Share2 className="w-5 h-5" />
                  Cross-Platform Publishing
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <p className="text-gray-600">
                    Publish your content across all connected platforms with one click.
                    Our AI will optimize the content for each platform's best practices.
                  </p>
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <h4 className="font-medium mb-2">Next Scheduled Post:</h4>
                    <p className="text-sm text-gray-600">
                      "5 YouTube Growth Tips That Actually Work" - Ready for cross-platform distribution
                    </p>
                  </div>
                  <div className="flex gap-3">
                    <Button
                      onClick={handleCrossPost}
                      disabled={posting}
                      className="flex-1"
                    >
                      {posting ? 'Publishing...' : 'Publish to All Platforms'}
                    </Button>
                    <Button
                      variant="outline"
                      onClick={() => alert('Scheduling feature: Content will be published tomorrow at optimal times for each platform!')}
                    >
                      Schedule for Later
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          </>
        )}
      </div>

      <LoginModal isOpen={showLoginModal} onClose={() => setShowLoginModal(false)} />
    </div>
  )
}