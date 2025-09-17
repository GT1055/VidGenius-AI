'use client'

import { useUser } from '@/contexts/UserContext'
import { useRouter } from 'next/navigation'
import { useEffect } from 'react'

export default function VideosPage() {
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
          <h1 className="text-3xl font-bold text-white mb-2">Videos</h1>
          <p className="text-gray-300">Manage and optimize your YouTube videos</p>
        </div>

        <div className="bg-white/10 backdrop-blur-md border border-white/20 rounded-lg p-8 text-center">
          <h2 className="text-xl font-semibold text-white mb-4">Videos Management</h2>
          <p className="text-gray-300 mb-6">
            This feature will allow you to manage your YouTube videos, view analytics, and optimize performance.
          </p>
          <div className="text-purple-400">
            Coming soon...
          </div>
        </div>
      </div>
    </div>
  )
}