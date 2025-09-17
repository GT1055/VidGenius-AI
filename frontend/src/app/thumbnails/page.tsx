'use client'

import { useUser } from '@/contexts/UserContext'
import { useRouter } from 'next/navigation'
import { useEffect } from 'react'

export default function ThumbnailsPage() {
  const { isLoggedIn } = useUser()
  const router = useRouter()

  useEffect(() => {
    if (!isLoggedIn) {
      router.push('/login')
    }
  }, [isLoggedIn, router])

  if (!isLoggedIn) {
    return null
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 p-6">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2">Thumbnails</h1>
          <p className="text-gray-300">Create and optimize eye-catching thumbnails</p>
        </div>

        <div className="bg-white/10 backdrop-blur-md border border-white/20 rounded-lg p-8 text-center">
          <h2 className="text-xl font-semibold text-white mb-4">Thumbnail Generator</h2>
          <p className="text-gray-300 mb-6">
            Create compelling thumbnails that increase click-through rates and boost your video performance.
          </p>
          <div className="text-purple-400">
            Coming soon...
          </div>
        </div>
      </div>
    </div>
  )
}