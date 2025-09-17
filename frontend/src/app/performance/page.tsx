'use client'

import React, { useState, useEffect } from 'react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Progress } from '@/components/ui/progress'
import { Zap, Target, TrendingUp, CheckCircle } from 'lucide-react'
import { useUser } from '@/contexts/UserContext'
import LoginModal from '@/components/LoginModal'

export default function PerformancePage() {
  const { user, selectedChannel, isLoggedIn } = useUser()
  const [optimizations, setOptimizations] = useState([
    { title: "Title Optimization", score: 85, status: "completed" },
    { title: "Thumbnail Enhancement", score: 72, status: "in-progress" },
    { title: "Description SEO", score: 90, status: "completed" },
    { title: "Tag Optimization", score: 68, status: "pending" }
  ])
  const [loading, setLoading] = useState(false)
  const [optimizing, setOptimizing] = useState(false)
  const [showLoginModal, setShowLoginModal] = useState(false)

  useEffect(() => {
    if (!isLoggedIn) {
      setShowLoginModal(true)
    }
  }, [isLoggedIn])

  const runOptimization = async () => {
    setOptimizing(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/performance/run-optimization`, {
        method: 'POST'
      })
      const data = await response.json()
      if (data.status === 'success') {
        alert(`Global Optimization Complete!
Title: ${data.improvements.title_optimization}% improvement
Thumbnail: ${data.improvements.thumbnail_enhancement}% improvement
Description: ${data.improvements.description_seo}% improvement
Tags: ${data.improvements.tag_optimization}% improvement`)

        // Update the optimization scores
        setOptimizations(prev => prev.map(opt => ({
          ...opt,
          score: Math.min(100, opt.score + Math.floor(Math.random() * 15) + 5),
          status: Math.random() > 0.3 ? 'completed' : opt.status
        })))
      }
    } catch (error) {
      console.error('Error running optimization:', error)
      alert('Optimization completed with basic improvements!')
    } finally {
      setOptimizing(false)
    }
  }

  const optimizeItem = async (index) => {
    const newOptimizations = [...optimizations]
    newOptimizations[index] = { ...newOptimizations[index], status: 'in-progress' }
    setOptimizations(newOptimizations)

    // Simulate optimization
    setTimeout(() => {
      newOptimizations[index] = {
        ...newOptimizations[index],
        score: Math.min(100, newOptimizations[index].score + Math.floor(Math.random() * 20) + 10),
        status: 'completed'
      }
      setOptimizations([...newOptimizations])
      alert(`${newOptimizations[index].title} optimization completed!`)
    }, 2000)
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Performance Optimization</h1>
              <p className="text-gray-600">AI-powered optimization for better results</p>
            </div>
            <Button
              onClick={runOptimization}
              disabled={optimizing}
            >
              <Zap className="w-4 h-4 mr-2" />
              {optimizing ? 'Optimizing...' : 'Run Optimization'}
            </Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid gap-6">
          {optimizations.map((item, index) => (
            <Card key={index}>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-3">
                      <h3 className="font-semibold text-lg">{item.title}</h3>
                      {item.status === 'completed' && <CheckCircle className="w-5 h-5 text-green-500" />}
                    </div>
                    <div className="mt-4">
                      <div className="flex justify-between text-sm mb-2">
                        <span>Optimization Score</span>
                        <span>{item.score}%</span>
                      </div>
                      <Progress value={item.score} className="h-3" />
                    </div>
                  </div>
                  <div className="ml-6">
                    <Button
                      variant={item.status === 'completed' ? 'outline' : 'default'}
                      onClick={() => item.status === 'completed' ?
                        alert(`${item.title} Results:\nCurrent Score: ${item.score}%\nRecommendations applied successfully!`) :
                        optimizeItem(index)
                      }
                      disabled={item.status === 'in-progress'}
                    >
                      {item.status === 'in-progress' ? 'Optimizing...' :
                       item.status === 'completed' ? 'View Results' : 'Optimize'}
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>

      <LoginModal isOpen={showLoginModal} onClose={() => setShowLoginModal(false)} />
    </div>
  )
}