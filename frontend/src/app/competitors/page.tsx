'use client'

import React from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Eye, Users, TrendingUp, Play } from 'lucide-react'

export default function CompetitorsPage() {
  const competitors = [
    { name: "TechReviewer", subscribers: "2.5M", avgViews: "150K", growth: "+12%", niche: "Tech Reviews" },
    { name: "CreatorTips", subscribers: "890K", avgViews: "75K", growth: "+8%", niche: "YouTube Tips" },
    { name: "VideoMaster", subscribers: "1.2M", avgViews: "95K", growth: "+15%", niche: "Video Editing" }
  ]

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Competitor Analysis</h1>
              <p className="text-gray-600">Track your competitors' performance</p>
            </div>
            <Button>Add Competitor</Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid gap-6">
          {competitors.map((competitor, index) => (
            <Card key={index}>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div className="flex-1">
                    <h3 className="font-semibold text-xl">{competitor.name}</h3>
                    <Badge variant="outline" className="mt-2">{competitor.niche}</Badge>
                    <div className="flex items-center gap-6 mt-4">
                      <div className="flex items-center"><Users className="w-4 h-4 mr-2" />{competitor.subscribers} subscribers</div>
                      <div className="flex items-center"><Eye className="w-4 h-4 mr-2" />{competitor.avgViews} avg views</div>
                      <div className="flex items-center text-green-600"><TrendingUp className="w-4 h-4 mr-2" />{competitor.growth}</div>
                    </div>
                  </div>
                  <div className="flex gap-2">
                    <Button variant="outline"><Play className="w-4 h-4 mr-2" />View Channel</Button>
                    <Button>Analyze</Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </div>
  )
}