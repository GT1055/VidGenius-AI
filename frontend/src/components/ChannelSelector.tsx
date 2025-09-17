'use client'

import React, { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import { ChevronDown, Users, Video, Eye, Plus } from 'lucide-react'
import { useUser } from '@/contexts/UserContext'

export default function ChannelSelector() {
  const { user, channels, selectedChannel, selectChannel, connectYouTube, loading } = useUser()
  const [isOpen, setIsOpen] = useState(false)

  if (!user || channels.length === 0) return null

  const formatNumber = (num: number) => {
    if (num >= 1000000) {
      return `${(num / 1000000).toFixed(1)}M`
    } else if (num >= 1000) {
      return `${(num / 1000).toFixed(1)}K`
    }
    return num.toString()
  }

  return (
    <div className="relative">
      <Button
        variant="outline"
        onClick={() => setIsOpen(!isOpen)}
        className="w-full justify-between p-3 h-auto"
      >
        <div className="flex items-center space-x-3">
          {selectedChannel?.thumbnail && (
            <img
              src={selectedChannel.thumbnail}
              alt={selectedChannel.title}
              className="w-8 h-8 rounded-full object-cover"
            />
          )}
          <div className="text-left">
            <div className="font-semibold text-sm">
              {selectedChannel?.title || 'Select Channel'}
            </div>
            {selectedChannel && (
              <div className="text-xs text-gray-500">
                {formatNumber(selectedChannel.subscribers)} subscribers
              </div>
            )}
          </div>
        </div>
        <ChevronDown className={`w-4 h-4 transition-transform ${isOpen ? 'rotate-180' : ''}`} />
      </Button>

      {isOpen && (
        <Card className="absolute top-full left-0 right-0 mt-2 z-50 shadow-lg">
          <CardContent className="p-2">
            <div className="space-y-2">
              {channels.map((channel) => (
                <button
                  key={channel.id}
                  onClick={() => {
                    selectChannel(channel.id)
                    setIsOpen(false)
                  }}
                  className={`w-full p-3 text-left rounded-lg hover:bg-gray-50 transition-colors ${
                    selectedChannel?.id === channel.id ? 'bg-blue-50 border border-blue-200' : ''
                  }`}
                >
                  <div className="flex items-start space-x-3">
                    <img
                      src={channel.thumbnail}
                      alt={channel.title}
                      className="w-10 h-10 rounded-full object-cover"
                    />
                    <div className="flex-1">
                      <div className="font-semibold text-sm">{channel.title}</div>
                      <div className="text-xs text-gray-500 mb-2">
                        {channel.handle || `@${channel.title.toLowerCase().replace(/\s+/g, '')}`}
                      </div>
                      <div className="flex items-center space-x-4 text-xs text-gray-600">
                        <div className="flex items-center">
                          <Users className="w-3 h-3 mr-1" />
                          {formatNumber(channel.subscribers)}
                        </div>
                        <div className="flex items-center">
                          <Video className="w-3 h-3 mr-1" />
                          {channel.total_videos}
                        </div>
                        <div className="flex items-center">
                          <Eye className="w-3 h-3 mr-1" />
                          {formatNumber(channel.total_views)}
                        </div>
                      </div>
                    </div>
                  </div>
                </button>
              ))}

              <div className="border-t pt-2 mt-2">
                <button
                  onClick={() => {
                    connectYouTube()
                    setIsOpen(false)
                  }}
                  disabled={loading}
                  className="w-full p-3 text-left rounded-lg hover:bg-gray-50 transition-colors flex items-center space-x-3"
                >
                  <div className="w-10 h-10 bg-gray-100 rounded-full flex items-center justify-center">
                    <Plus className="w-5 h-5 text-gray-500" />
                  </div>
                  <div>
                    <div className="font-medium text-sm">Connect New Channel</div>
                    <div className="text-xs text-gray-500">Add another YouTube channel</div>
                  </div>
                </button>
              </div>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  )
}