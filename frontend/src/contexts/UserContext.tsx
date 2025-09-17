'use client'

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react'

interface User {
  id: string
  email: string
  name: string
  avatar: string
  plan?: string
  credits_remaining?: number
}

interface Channel {
  id: string
  title: string
  description?: string
  subscribers: number
  total_videos: number
  total_views: number
  thumbnail: string
  handle?: string
  country?: string
  language?: string
}

interface UserContextType {
  user: User | null
  channels: Channel[]
  selectedChannel: Channel | null
  isLoggedIn: boolean
  login: (email: string, password: string) => Promise<{ success: boolean; error?: string }>
  register: (email: string, password: string, fullName?: string, username?: string) => Promise<{ success: boolean; error?: string }>
  logout: () => void
  selectChannel: (channelId: string) => Promise<void>
  connectYouTube: () => Promise<void>
  loading: boolean
}

const UserContext = createContext<UserContextType | undefined>(undefined)

interface UserProviderProps {
  children: ReactNode
}

export function UserProvider({ children }: UserProviderProps) {
  const [user, setUser] = useState<User | null>(null)
  const [channels, setChannels] = useState<Channel[]>([])
  const [selectedChannel, setSelectedChannel] = useState<Channel | null>(null)
  const [loading, setLoading] = useState(false)
  const [isLoggedIn, setIsLoggedIn] = useState(false)

  // Check if user is already logged in on app start
  useEffect(() => {
    const savedUser = localStorage.getItem('vidgenius_user')
    const savedChannels = localStorage.getItem('vidgenius_channels')
    const savedSelectedChannel = localStorage.getItem('vidgenius_selected_channel')

    if (savedUser) {
      setUser(JSON.parse(savedUser))
      setIsLoggedIn(true)
    }

    if (savedChannels) {
      setChannels(JSON.parse(savedChannels))
    }

    if (savedSelectedChannel) {
      setSelectedChannel(JSON.parse(savedSelectedChannel))
    }
  }, [])

  const login = async (email: string, password: string) => {
    setLoading(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ email, password })
      })

      const data = await response.json()

      if (response.ok && data.status === 'success') {
        setUser(data.user)
        setChannels(data.channels || [])
        setSelectedChannel(data.channels?.[0] || null) // Auto-select first channel if exists
        setIsLoggedIn(true)

        // Save to localStorage
        localStorage.setItem('vidgenius_user', JSON.stringify(data.user))
        localStorage.setItem('vidgenius_channels', JSON.stringify(data.channels || []))
        if (data.channels?.[0]) {
          localStorage.setItem('vidgenius_selected_channel', JSON.stringify(data.channels[0]))
        }
        localStorage.setItem('vidgenius_token', data.token)

        return { success: true }
      } else {
        return { success: false, error: data.detail || 'Login failed' }
      }
    } catch (error) {
      console.error('Login error:', error)
      return { success: false, error: 'Network error. Please check your connection.' }
    } finally {
      setLoading(false)
    }
  }

  const register = async (email: string, password: string, fullName?: string, username?: string) => {
    setLoading(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          email,
          password,
          full_name: fullName,
          username
        })
      })

      const data = await response.json()

      if (response.ok && data.status === 'success') {
        setUser(data.user)
        setChannels([]) // New users have no channels initially
        setSelectedChannel(null)
        setIsLoggedIn(true)

        // Save to localStorage
        localStorage.setItem('vidgenius_user', JSON.stringify(data.user))
        localStorage.setItem('vidgenius_channels', JSON.stringify([]))
        localStorage.setItem('vidgenius_token', data.token)

        return { success: true }
      } else {
        return { success: false, error: data.detail || 'Registration failed' }
      }
    } catch (error) {
      console.error('Registration error:', error)
      return { success: false, error: 'Network error. Please check your connection.' }
    } finally {
      setLoading(false)
    }
  }

  const logout = () => {
    setUser(null)
    setChannels([])
    setSelectedChannel(null)
    setIsLoggedIn(false)

    // Clear localStorage
    localStorage.removeItem('vidgenius_user')
    localStorage.removeItem('vidgenius_channels')
    localStorage.removeItem('vidgenius_selected_channel')
    localStorage.removeItem('vidgenius_token')
  }

  const selectChannel = async (channelId: string) => {
    const channel = channels.find(c => c.id === channelId)
    if (channel) {
      setSelectedChannel(channel)
      localStorage.setItem('vidgenius_selected_channel', JSON.stringify(channel))

      // Also update backend
      try {
        await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/user/select-channel`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ channel_id: channelId })
        })
      } catch (error) {
        console.error('Error selecting channel:', error)
      }
    }
  }

  const connectYouTube = async () => {
    setLoading(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/youtube/connect`, {
        method: 'POST'
      })

      const data = await response.json()

      if (data.status === 'success') {
        // Open the real Google OAuth URL
        if (data.auth_url) {
          window.open(data.auth_url, '_blank')
          alert('Google OAuth window opened! Please complete the authorization.')
        } else {
          alert('YouTube channel connection initiated! You would be redirected to Google OAuth in a real app.')
        }
      } else if (data.status === 'demo') {
        alert('Demo mode: ' + data.message)
      } else {
        alert('Error: ' + (data.message || 'Failed to connect YouTube'))
      }
    } catch (error) {
      console.error('YouTube connect error:', error)
      alert('Failed to connect to backend. Please check if the server is running.')
    } finally {
      setLoading(false)
    }
  }

  const value: UserContextType = {
    user,
    channels,
    selectedChannel,
    isLoggedIn,
    login,
    register,
    logout,
    selectChannel,
    connectYouTube,
    loading
  }

  return (
    <UserContext.Provider value={value}>
      {children}
    </UserContext.Provider>
  )
}

export function useUser() {
  const context = useContext(UserContext)
  if (context === undefined) {
    throw new Error('useUser must be used within a UserProvider')
  }
  return context
}