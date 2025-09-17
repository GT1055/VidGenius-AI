'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { Play, Star, Check, TrendingUp, Users, Zap, Target } from 'lucide-react';

export default function LandingPage() {
  const [selectedFeature, setSelectedFeature] = useState('ai-content');
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    setIsVisible(true);
  }, []);

  const features = [
    {
      id: 'ai-content',
      icon: '🤖',
      title: 'AI Content Generation',
      description: 'Automatically generate optimized titles, descriptions, and tags using advanced AI',
      stats: '10x faster content creation'
    },
    {
      id: 'playlists',
      icon: '🎵',
      title: 'Smart Playlist Management',
      description: '5 content flow strategies to maximize audience retention and engagement',
      stats: '88% average retention rate'
    },
    {
      id: 'performance',
      icon: '⚡',
      title: 'Performance Optimization',
      description: 'Real-time auto-triggers and AI-powered performance optimization',
      stats: '127 optimizations/month'
    },
    {
      id: 'cross-platform',
      icon: '📱',
      title: 'Cross-Platform Distribution',
      description: 'Optimize for Instagram Reels, TikTok, YouTube Shorts, and Instagram Stories',
      stats: '3.2x engagement multiplier'
    },
    {
      id: 'keywords',
      icon: '🔍',
      title: 'Advanced Keyword Research',
      description: 'Discover trending keywords and optimize for multilingual audiences',
      stats: '85% search visibility increase'
    },
    {
      id: 'competitors',
      icon: '🎯',
      title: 'Competitor Analysis',
      description: 'Track competitor strategies and identify market opportunities',
      stats: 'Stay ahead of competition'
    }
  ];

  const languages = ['English', 'Hindi', 'Punjabi', 'Tamil', 'Telugu', 'Bengali', 'Marathi', 'Gujarati'];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-2">
              <div className="text-2xl font-bold text-blue-600">🎬</div>
              <div className="text-2xl font-bold text-gray-900">VidGenius AI</div>
              <div className="text-sm text-gray-500 hidden sm:block">YouTube SEO Platform</div>
            </div>
            
            <nav className="hidden md:flex space-x-8">
              <Link href="/dashboard" className="text-gray-700 hover:text-blue-600 font-medium">Dashboard</Link>
              <Link href="#features" className="text-gray-700 hover:text-blue-600 font-medium">Features</Link>
              <Link href="#pricing" className="text-gray-700 hover:text-blue-600 font-medium">Pricing</Link>
              <Link href="#about" className="text-gray-700 hover:text-blue-600 font-medium">About</Link>
            </nav>

            <div className="flex items-center space-x-4">
              <select className="text-sm border border-gray-300 rounded-lg px-2 py-1">
                <option>🇺🇸 English</option>
                <option>🇮🇳 हिंदी</option>
                <option>🇮🇳 ਪੰਜਾਬੀ</option>
              </select>
              <Link href="/dashboard" className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg font-medium">
                Get Started Free
              </Link>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative pt-20 pb-32 overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-br from-blue-50/50 via-white to-purple-50/50"></div>
        <div className="absolute inset-0">
          <div className="absolute top-20 left-10 w-72 h-72 bg-blue-300 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse"></div>
          <div className="absolute top-40 right-10 w-72 h-72 bg-purple-300 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse delay-1000"></div>
        </div>

        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <div className={`transition-all duration-1000 ${isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'}`}>
              <div className="inline-flex items-center px-4 py-2 bg-blue-100 text-blue-800 rounded-full text-sm font-medium mb-6">
                <Star className="w-4 h-4 mr-2" />
                Trusted by 50,000+ Content Creators
              </div>

              <h1 className="text-5xl md:text-7xl font-bold text-gray-900 mb-8 leading-tight">
                <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-blue-800 bg-clip-text text-transparent">
                  AI-Powered
                </span>
                <br />
                <span className="text-gray-900">YouTube Growth</span>
                <br />
                <span className="bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
                  Platform
                </span>
              </h1>
            
              <p className="text-xl md:text-2xl text-gray-600 mb-12 max-w-4xl mx-auto leading-relaxed">
                Optimize titles, descriptions, tags, and thumbnails with advanced AI insights.
                <br />
                <span className="text-blue-600 font-semibold">No Video Generation • Pure SEO Excellence</span>
              </p>

              <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
                <Link href="/dashboard" className="group bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white px-8 py-4 rounded-xl text-lg font-semibold shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 flex items-center justify-center">
                  <Zap className="w-5 h-5 mr-2 group-hover:animate-pulse" />
                  Start Free Trial
                </Link>
                <button className="group border-2 border-gray-300 hover:border-blue-600 text-gray-700 hover:text-blue-600 px-8 py-4 rounded-xl text-lg font-semibold transition-all duration-200 flex items-center justify-center">
                  <Play className="w-5 h-5 mr-2 group-hover:text-blue-600" />
                  Watch Demo
                </button>
              </div>

              <div className="flex flex-wrap justify-center items-center gap-8 mb-16 text-sm text-gray-500">
                <div className="flex items-center">
                  <Check className="w-4 h-4 text-green-500 mr-2" />
                  Free 14-day trial
                </div>
                <div className="flex items-center">
                  <Check className="w-4 h-4 text-green-500 mr-2" />
                  No credit card required
                </div>
                <div className="flex items-center">
                  <Check className="w-4 h-4 text-green-500 mr-2" />
                  Cancel anytime
                </div>
              </div>
            </div>

            {/* Live Stats */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-8 max-w-4xl mx-auto">
              <div className="text-center">
                <div className="text-3xl font-bold text-blue-600">127</div>
                <div className="text-sm text-gray-600">Auto-Optimizations/Month</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-purple-600">3.2x</div>
                <div className="text-sm text-gray-600">Engagement Multiplier</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-green-600">85%</div>
                <div className="text-sm text-gray-600">Search Visibility Boost</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-orange-600">8+</div>
                <div className="text-sm text-gray-600">Languages Supported</div>
              </div>
            </div>
          </div>
        </div>

        {/* Background Elements */}
        <div className="absolute top-1/4 left-10 w-32 h-32 bg-blue-200 rounded-full opacity-20 animate-pulse"></div>
        <div className="absolute bottom-1/4 right-10 w-24 h-24 bg-purple-200 rounded-full opacity-20 animate-bounce"></div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Complete YouTube SEO Platform
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Everything you need to optimize your YouTube performance across multiple platforms and languages
            </p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Feature List */}
            <div className="lg:col-span-1">
              <div className="space-y-4">
                {features.map((feature) => (
                  <div
                    key={feature.id}
                    className={`p-4 rounded-lg cursor-pointer transition-all ${
                      selectedFeature === feature.id
                        ? 'bg-blue-50 border-2 border-blue-200'
                        : 'bg-gray-50 hover:bg-gray-100 border-2 border-transparent'
                    }`}
                    onClick={() => setSelectedFeature(feature.id)}
                  >
                    <div className="flex items-center space-x-3">
                      <div className="text-2xl">{feature.icon}</div>
                      <div>
                        <h3 className="font-semibold text-gray-900">{feature.title}</h3>
                        <p className="text-sm text-blue-600 font-medium">{feature.stats}</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Feature Details */}
            <div className="lg:col-span-2">
              {features.map((feature) => (
                <div
                  key={feature.id}
                  className={selectedFeature === feature.id ? 'block' : 'hidden'}
                >
                  <div className="bg-gradient-to-br from-blue-50 to-purple-50 p-8 rounded-xl">
                    <div className="flex items-center space-x-4 mb-6">
                      <div className="text-4xl">{feature.icon}</div>
                      <div>
                        <h3 className="text-2xl font-bold text-gray-900">{feature.title}</h3>
                        <p className="text-blue-600 font-semibold">{feature.stats}</p>
                      </div>
                    </div>
                    
                    <p className="text-lg text-gray-700 mb-6">{feature.description}</p>
                    
                    <div className="bg-white p-6 rounded-lg shadow-sm">
                      <h4 className="font-semibold text-gray-900 mb-3">Key Capabilities:</h4>
                      <div className="grid grid-cols-2 gap-4">
                        {feature.id === 'ai-content' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>AI Title Generation</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Smart Descriptions</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Optimized Tags</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Multilingual Content</span></div>
                          </>
                        )}
                        {feature.id === 'playlists' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Hook First Strategy</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Gradual Build</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Story Arc Planning</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Performance Analytics</span></div>
                          </>
                        )}
                        {feature.id === 'performance' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Real-time Triggers</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Auto-optimization</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>CTR Monitoring</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Retention Analysis</span></div>
                          </>
                        )}
                        {feature.id === 'cross-platform' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Instagram Reels</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>TikTok Optimization</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>YouTube Shorts</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Instagram Stories</span></div>
                          </>
                        )}
                        {feature.id === 'keywords' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Trending Discovery</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Competition Analysis</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Multilingual Research</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Search Volume Data</span></div>
                          </>
                        )}
                        {feature.id === 'competitors' && (
                          <>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Performance Tracking</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Strategy Analysis</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Gap Identification</span></div>
                            <div className="flex items-center space-x-2"><span className="text-green-500">✓</span><span>Trend Prediction</span></div>
                          </>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* Multilingual Support */}
      <section className="py-20 bg-gradient-to-r from-blue-600 to-purple-600">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center text-white">
            <h2 className="text-4xl font-bold mb-6">
              🌐 Complete Multilingual Support
            </h2>
            <p className="text-xl mb-12 opacity-90">
              Optimize your content for audiences across India and beyond
            </p>
            
            <div className="grid grid-cols-2 md:grid-cols-4 gap-6 max-w-4xl mx-auto">
              {languages.map((language, index) => (
                <div key={index} className="bg-white/10 backdrop-blur-sm rounded-lg p-4">
                  <div className="text-2xl mb-2">
                    {language === 'English' ? '🇺🇸' : '🇮🇳'}
                  </div>
                  <div className="font-semibold">{language}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gray-900 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-4xl font-bold mb-6">
            Ready to Transform Your YouTube Performance?
          </h2>
          <p className="text-xl mb-12 opacity-90">
            Join thousands of creators who've boosted their performance with VidGenius AI
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/dashboard" className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-lg text-lg font-semibold">
              🚀 Start Free Trial - No Credit Card Required
            </Link>
            <button className="border border-gray-600 hover:border-white text-gray-300 hover:text-white px-8 py-4 rounded-lg text-lg font-semibold">
              📞 Schedule Demo
            </button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-50 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <div className="text-2xl font-bold text-blue-600">🎬</div>
                <div className="text-xl font-bold text-gray-900">VidGenius AI</div>
              </div>
              <p className="text-gray-600">
                AI-Powered YouTube SEO Optimization for Multiplatform Multilingual Content
              </p>
            </div>
            
            <div>
              <h3 className="font-semibold text-gray-900 mb-4">Features</h3>
              <div className="space-y-2 text-gray-600">
                <div>AI Content Generation</div>
                <div>Smart Playlists</div>
                <div>Performance Optimization</div>
                <div>Cross-Platform Distribution</div>
              </div>
            </div>
            
            <div>
              <h3 className="font-semibold text-gray-900 mb-4">Platform</h3>
              <div className="space-y-2 text-gray-600">
                <div>Dashboard</div>
                <div>Analytics</div>
                <div>Bulk Operations</div>
                <div>Indian Music Hub</div>
              </div>
            </div>
            
            <div>
              <h3 className="font-semibold text-gray-900 mb-4">Support</h3>
              <div className="space-y-2 text-gray-600">
                <div>Documentation</div>
                <div>API Reference</div>
                <div>Community</div>
                <div>Contact Us</div>
              </div>
            </div>
          </div>
          
          <div className="border-t border-gray-200 mt-8 pt-8 flex flex-col md:flex-row justify-between items-center">
            <div className="text-gray-600">
              © 2025 VidGenius AI. All rights reserved.
            </div>
            <div className="flex space-x-6 text-gray-600">
              <Link href="/privacy">Privacy Policy</Link>
              <Link href="/terms">Terms of Service</Link>
              <Link href="/cookies">Cookie Policy</Link>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}