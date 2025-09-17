'use client'

import { useState } from 'react'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { useUser } from '@/contexts/UserContext'
import {
  Home,
  Search,
  BarChart3,
  Video,
  Settings,
  PlayCircle,
  Target,
  Palette,
  Users,
  ChevronLeft,
  ChevronRight,
  Zap,
  TrendingUp,
  Globe,
  Music,
  Package,
  DollarSign,
  TestTube,
  Layers
} from 'lucide-react'

const Navigation = () => {
  const pathname = usePathname()
  const { isLoggedIn } = useUser()
  const [collapsed, setCollapsed] = useState(false)

  const navigation = [
    { name: 'Dashboard', href: '/dashboard', icon: Home },
    { name: 'Analytics', href: '/analytics', icon: BarChart3 },
    { name: 'Performance', href: '/performance', icon: TrendingUp },
    { name: 'Keywords', href: '/keywords', icon: Search },
    { name: 'Competitors', href: '/competitors', icon: Target },
    { name: 'Cross-Platform', href: '/cross-platform', icon: Globe },
    { name: 'Indian Music', href: '/indian-music', icon: Music },
    { name: 'Playlists', href: '/playlists', icon: PlayCircle },
    { name: 'A/B Testing', href: '/test-features', icon: TestTube },
    { name: 'Bulk Operations', href: '/bulk-operations', icon: Package },
    { name: 'Pricing', href: '/pricing', icon: DollarSign },
    { name: 'Videos', href: '/videos', icon: Video },
    { name: 'AI Tools', href: '/ai', icon: Zap },
    { name: 'Thumbnails', href: '/thumbnails', icon: Palette },
    { name: 'Creators', href: '/creators', icon: Users },
    { name: 'Settings', href: '/settings', icon: Settings }
  ]

  return (
    <div className={`fixed left-0 top-0 h-full bg-white border-r border-gray-200 transition-all duration-300 z-40 overflow-y-auto ${
      collapsed ? 'w-16' : 'w-64'
    }`}>
      <div className="flex items-center justify-between p-4 border-b border-gray-200">
        {!collapsed && (
          <div className="flex items-center space-x-2">
            <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center">
              <Zap className="w-5 h-5 text-white" />
            </div>
            <span className="text-xl font-bold text-gray-900">VidGenius</span>
          </div>
        )}
        <button
          onClick={() => setCollapsed(!collapsed)}
          className="p-1 rounded-lg hover:bg-gray-100 transition-colors"
        >
          {collapsed ? (
            <ChevronRight className="w-5 h-5 text-gray-600" />
          ) : (
            <ChevronLeft className="w-5 h-5 text-gray-600" />
          )}
        </button>
      </div>

      <nav className="p-4 space-y-2">
        {navigation.map((item) => {
          const isActive = pathname === item.href
          return (
            <Link
              key={item.name}
              href={item.href}
              className={`flex items-center space-x-3 px-3 py-2 rounded-lg transition-colors group ${
                isActive
                  ? 'bg-blue-50 text-blue-700 border border-blue-200'
                  : 'text-gray-700 hover:bg-gray-50'
              }`}
            >
              <item.icon className={`w-5 h-5 ${isActive ? 'text-blue-700' : 'text-gray-500 group-hover:text-gray-700'}`} />
              {!collapsed && (
                <span className={`font-medium ${isActive ? 'text-blue-700' : 'text-gray-700'}`}>
                  {item.name}
                </span>
              )}
            </Link>
          )
        })}
      </nav>

      {!collapsed && (
        <div className="absolute bottom-4 left-4 right-4">
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
            <div className="flex items-center space-x-2 mb-2">
              <Zap className="w-4 h-4 text-blue-600" />
              <span className="text-sm font-medium text-blue-900">Pro Features</span>
            </div>
            <p className="text-xs text-blue-700 mb-2">
              Unlock advanced analytics, unlimited keywords, and AI insights
            </p>
            <button className="w-full bg-blue-600 text-white text-xs px-3 py-2 rounded-md hover:bg-blue-700 transition-colors">
              Upgrade Now
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

export default Navigation
