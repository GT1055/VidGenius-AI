'use client';

import { useState, useEffect } from 'react';
import MusicPreview from '../../components/MusicPreview';
import MusicPlayerModal from '../../components/MusicPlayerModal';

interface MusicGeneration {
  id: string;
  title: string;
  language: string;
  genre: string;
  festival?: string;
  duration: number;
  mood: string;
  createdAt: string;
  audioUrl?: string;
  lyricsUrl?: string;
  status: 'generating' | 'completed' | 'failed';
}

const supportedLanguages = [
  { code: 'hi', name: 'Hindi', flag: '🇮🇳', speakers: '600M+' },
  { code: 'ta', name: 'Tamil', flag: '🇮🇳', speakers: '75M+' },
  { code: 'te', name: 'Telugu', flag: '🇮🇳', speakers: '95M+' },
  { code: 'bn', name: 'Bengali', flag: '🇮🇳', speakers: '300M+' },
  { code: 'mr', name: 'Marathi', flag: '🇮🇳', speakers: '83M+' },
  { code: 'gu', name: 'Gujarati', flag: '🇮🇳', speakers: '56M+' },
  { code: 'kn', name: 'Kannada', flag: '🇮🇳', speakers: '44M+' },
  { code: 'ml', name: 'Malayalam', flag: '🇮🇳', speakers: '34M+' },
  { code: 'pa', name: 'Punjabi', flag: '🇮🇳', speakers: '33M+' },
  { code: 'or', name: 'Odia', flag: '🇮🇳', speakers: '37M+' }
];

const supportedGenres = [
  { name: 'bollywood', description: 'Modern Hindi film music', popularity: 'Very High' },
  { name: 'classical', description: 'Indian classical music traditions', popularity: 'High' },
  { name: 'folk', description: 'Traditional regional folk music', popularity: 'High' },
  { name: 'devotional', description: 'Spiritual and religious music', popularity: 'Very High' },
  { name: 'qawwali', description: 'Sufi devotional music', popularity: 'Medium' },
  { name: 'bhangra', description: 'Punjabi folk dance music', popularity: 'High' },
  { name: 'carnatic', description: 'South Indian classical music', popularity: 'Medium' },
  { name: 'hindustani', description: 'North Indian classical music', popularity: 'Medium' },
  { name: 'bhajan', description: 'Devotional Hindu music', popularity: 'High' },
  { name: 'kirtan', description: 'Call-and-response devotional music', popularity: 'Medium' }
];

const supportedFestivals = [
  { name: 'diwali', season: 'October-November', type: 'Hindu', style: 'Celebratory' },
  { name: 'holi', season: 'March', type: 'Hindu', style: 'Playful and energetic' },
  { name: 'eid', season: 'Variable', type: 'Islamic', style: 'Joyful and peaceful' },
  { name: 'navratri', season: 'September-October', type: 'Hindu', style: 'Dance and devotional' },
  { name: 'durga_puja', season: 'September-October', type: 'Hindu', style: 'Devotional and festive' },
  { name: 'ganesh_chaturthi', season: 'August-September', type: 'Hindu', style: 'Devotional and rhythmic' },
  { name: 'karva_chauth', season: 'October-November', type: 'Hindu', style: 'Traditional and romantic' },
  { name: 'raksha_bandhan', season: 'August', type: 'Hindu', style: 'Family-oriented and warm' },
  { name: 'janmashtami', season: 'August-September', type: 'Hindu', style: 'Devotional and playful' },
  { name: 'onam', season: 'August-September', type: 'Hindu', style: 'Traditional Kerala style' },
  { name: 'pongal', season: 'January', type: 'Hindu', style: 'Harvest celebration' },
  { name: 'baisakhi', season: 'April', type: 'Sikh', style: 'Punjabi folk and bhangra' }
];

const sampleGenerations: MusicGeneration[] = [
  {
    id: '1',
    title: 'Diwali Celebration Song for Kids',
    language: 'Hindi',
    genre: 'devotional',
    festival: 'diwali',
    duration: 90,
    mood: 'happy',
    createdAt: '2 hours ago',
    audioUrl: 'https://www.soundjay.com/misc/sounds/bell-ringing-05.wav',
    status: 'completed'
  },
  {
    id: '2',
    title: 'Tamil Educational Background Music',
    language: 'Tamil',
    genre: 'folk',
    duration: 60,
    mood: 'calm',
    createdAt: '1 day ago',
    audioUrl: 'https://www.soundjay.com/buttons/sounds/button-10.wav',
    status: 'completed'
  },
  {
    id: '3',
    title: 'Punjabi Bhangra for Dance Videos',
    language: 'Punjabi',
    genre: 'bhangra',
    duration: 120,
    mood: 'exciting',
    createdAt: '3 days ago',
    status: 'generating'
  }
];

export default function IndianMusicDashboard() {
  const [generations, setGenerations] = useState<MusicGeneration[]>(sampleGenerations);
  const [showGenerateForm, setShowGenerateForm] = useState(false);
  const [selectedTab, setSelectedTab] = useState<'generate' | 'library' | 'analytics'>('generate');
  const [isGenerating, setIsGenerating] = useState(false);
  const [selectedMusic, setSelectedMusic] = useState<MusicGeneration | null>(null);
  const [showMusicPlayer, setShowMusicPlayer] = useState(false);

  // Form state
  const [formData, setFormData] = useState({
    prompt: '',
    language: 'hindi',
    genre: 'bollywood',
    festival: '',
    mood: 'happy',
    duration: 90,
    instrumental: true,
    includeLyrics: false
  });

  const handleGenerate = async () => {
    setIsGenerating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/indian-music/generate-indian-music`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      });
      
      const result = await response.json();
      console.log('Generated music:', result);
      
      // Add to generations list (in production, audioUrl would come from API response)
      const newGeneration: MusicGeneration = {
        id: Date.now().toString(),
        title: formData.prompt,
        language: formData.language,
        genre: formData.genre,
        festival: formData.festival,
        duration: formData.duration,
        mood: formData.mood,
        createdAt: 'Just now',
        audioUrl: result.indian_music?.audio_url || 'https://www.soundjay.com/misc/sounds/bell-ringing-05.wav',
        status: 'completed'
      };
      
      setGenerations(prev => [newGeneration, ...prev]);
      setShowGenerateForm(false);
      
    } catch (error) {
      console.error('Generation failed:', error);
    } finally {
      setIsGenerating(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return 'text-green-600 bg-green-100';
      case 'generating': return 'text-blue-600 bg-blue-100';
      case 'failed': return 'text-red-600 bg-red-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-orange-500 to-red-600 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-4">
              <h1 className="text-2xl font-bold">🎵 SangeetAI</h1>
              <span className="text-sm opacity-90">Indian Music Generation Platform</span>
            </div>
            
            <div className="flex items-center space-x-3">
              <button
                onClick={() => setShowGenerateForm(true)}
                className="bg-white text-orange-600 hover:bg-gray-100 px-4 py-2 rounded-lg text-sm font-medium"
              >
                ✨ Generate Music
              </button>
              <button className="bg-orange-700 hover:bg-orange-800 text-white px-4 py-2 rounded-lg text-sm font-medium">
                🎼 My Library
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Tab Navigation */}
      <div className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-8">
            {[
              { key: 'generate', label: '🎵 Generate', desc: 'Create new music' },
              { key: 'library', label: '📚 Library', desc: 'Your generations' },
              { key: 'analytics', label: '📊 Analytics', desc: 'Performance stats' }
            ].map(tab => (
              <button
                key={tab.key}
                onClick={() => setSelectedTab(tab.key as any)}
                className={`py-4 px-2 border-b-2 font-medium text-sm ${
                  selectedTab === tab.key
                    ? 'border-orange-500 text-orange-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                <div className="flex flex-col items-center">
                  <span>{tab.label}</span>
                  <span className="text-xs text-gray-400 mt-1">{tab.desc}</span>
                </div>
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {selectedTab === 'generate' && (
          <div>
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              <div className="bg-white rounded-lg shadow-sm p-6">
                <div className="flex items-center">
                  <div className="w-8 h-8 bg-orange-100 rounded-lg flex items-center justify-center">
                    <span className="text-orange-600 font-semibold">🇮🇳</span>
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Languages</p>
                    <p className="text-2xl font-semibold text-gray-900">10</p>
                  </div>
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-sm p-6">
                <div className="flex items-center">
                  <div className="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center">
                    <span className="text-purple-600 font-semibold">🎼</span>
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Genres</p>
                    <p className="text-2xl font-semibold text-gray-900">12+</p>
                  </div>
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-sm p-6">
                <div className="flex items-center">
                  <div className="w-8 h-8 bg-green-100 rounded-lg flex items-center justify-center">
                    <span className="text-green-600 font-semibold">🎉</span>
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Festivals</p>
                    <p className="text-2xl font-semibold text-gray-900">14+</p>
                  </div>
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-sm p-6">
                <div className="flex items-center">
                  <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
                    <span className="text-blue-600 font-semibold">👥</span>
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Coverage</p>
                    <p className="text-2xl font-semibold text-gray-900">1.2B+</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {/* Languages Card */}
              <div className="bg-white rounded-lg shadow-sm p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">🌍 Supported Languages</h3>
                <div className="space-y-2 max-h-64 overflow-y-auto">
                  {supportedLanguages.map(lang => (
                    <div key={lang.code} className="flex items-center justify-between p-2 hover:bg-gray-50 rounded">
                      <div className="flex items-center space-x-3">
                        <span className="text-lg">{lang.flag}</span>
                        <div>
                          <p className="font-medium text-gray-900">{lang.name}</p>
                          <p className="text-sm text-gray-500">{lang.speakers} speakers</p>
                        </div>
                      </div>
                      <button className="text-orange-600 hover:text-orange-700 text-sm">
                        Generate
                      </button>
                    </div>
                  ))}
                </div>
              </div>

              {/* Genres Card */}
              <div className="bg-white rounded-lg shadow-sm p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">🎵 Music Genres</h3>
                <div className="space-y-2 max-h-64 overflow-y-auto">
                  {supportedGenres.slice(0, 8).map(genre => (
                    <div key={genre.name} className="p-2 hover:bg-gray-50 rounded">
                      <div className="flex items-center justify-between">
                        <p className="font-medium text-gray-900 capitalize">{genre.name}</p>
                        <span className={`px-2 py-1 rounded-full text-xs ${
                          genre.popularity === 'Very High' ? 'bg-green-100 text-green-800' :
                          genre.popularity === 'High' ? 'bg-blue-100 text-blue-800' :
                          'bg-gray-100 text-gray-800'
                        }`}>
                          {genre.popularity}
                        </span>
                      </div>
                      <p className="text-sm text-gray-500 mt-1">{genre.description}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Festivals Card */}
              <div className="bg-white rounded-lg shadow-sm p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">🎉 Festival Music</h3>
                <div className="space-y-2 max-h-64 overflow-y-auto">
                  {supportedFestivals.slice(0, 8).map(festival => (
                    <div key={festival.name} className="p-2 hover:bg-gray-50 rounded">
                      <div className="flex items-center justify-between">
                        <p className="font-medium text-gray-900 capitalize">{festival.name}</p>
                        <span className="text-xs text-gray-500">{festival.type}</span>
                      </div>
                      <p className="text-sm text-gray-500">{festival.season}</p>
                      <p className="text-xs text-gray-400 mt-1">{festival.style}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {selectedTab === 'library' && (
          <div>
            <div className="bg-white rounded-lg shadow-sm">
              <div className="px-6 py-4 border-b border-gray-200">
                <h2 className="text-lg font-semibold text-gray-900">Music Library</h2>
                <p className="text-sm text-gray-600">Your generated Indian music collection</p>
              </div>

              <div className="divide-y divide-gray-200">
                {generations.map(gen => (
                  <div key={gen.id} className="p-6 hover:bg-gray-50">
                    <div className="flex items-center justify-between">
                      <div className="flex-1">
                        <div className="flex items-center space-x-3 mb-2">
                          <h3 className="font-semibold text-gray-900">{gen.title}</h3>
                          <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(gen.status)}`}>
                            {gen.status}
                          </span>
                        </div>
                        
                        <div className="flex items-center space-x-4 text-sm text-gray-600 mb-2">
                          <span>🌍 {gen.language}</span>
                          <span>🎵 {gen.genre}</span>
                          {gen.festival && <span>🎉 {gen.festival}</span>}
                          <span>⏱️ {gen.duration}s</span>
                          <span>😊 {gen.mood}</span>
                        </div>
                        
                        <p className="text-sm text-gray-500">Created {gen.createdAt}</p>
                      </div>

                      <div className="flex items-center space-x-2">
                        {gen.status === 'completed' && (
                          <>
                            <MusicPreview
                              audioUrl={gen.audioUrl || 'https://www.soundjay.com/misc/sounds/bell-ringing-05.wav'}
                              title={gen.title}
                              duration={gen.duration}
                              size="sm"
                              className="mr-2"
                            />
                            <button 
                              onClick={() => {
                                setSelectedMusic(gen);
                                setShowMusicPlayer(true);
                              }}
                              className="bg-orange-50 text-orange-700 px-3 py-2 rounded text-sm hover:bg-orange-100"
                            >
                              🎧 Full Player
                            </button>
                            <button className="bg-blue-50 text-blue-700 px-3 py-2 rounded text-sm hover:bg-blue-100">
                              📥 Download
                            </button>
                          </>
                        )}
                        <button className="bg-gray-50 text-gray-700 px-3 py-2 rounded text-sm hover:bg-gray-100">
                          ⚙️ Settings
                        </button>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {selectedTab === 'analytics' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-white rounded-lg shadow-sm p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Language Distribution</h3>
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-gray-600">Hindi</span>
                  <span className="font-medium">40%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-orange-500 h-2 rounded-full" style={{width: '40%'}}></div>
                </div>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-sm p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Genre Popularity</h3>
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-gray-600">Bollywood</span>
                  <span className="font-medium">60%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-purple-500 h-2 rounded-full" style={{width: '60%'}}></div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Generate Music Modal */}
      {showGenerateForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-2xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6 border-b border-gray-200">
              <div className="flex items-center justify-between">
                <h3 className="text-lg font-semibold text-gray-900">🎵 Generate Indian Music</h3>
                <button
                  onClick={() => setShowGenerateForm(false)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  ✕
                </button>
              </div>
            </div>

            <div className="p-6 space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Music Description *
                </label>
                <textarea
                  value={formData.prompt}
                  onChange={(e) => setFormData({...formData, prompt: e.target.value})}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                  rows={3}
                  placeholder="Describe the music you want to create... e.g., 'Fun educational music for kids learning about Indian culture and festivals'"
                />
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Language</label>
                  <select
                    value={formData.language}
                    onChange={(e) => setFormData({...formData, language: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                  >
                    {supportedLanguages.map(lang => (
                      <option key={lang.code} value={lang.code}>{lang.flag} {lang.name}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Genre</label>
                  <select
                    value={formData.genre}
                    onChange={(e) => setFormData({...formData, genre: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                  >
                    {supportedGenres.map(genre => (
                      <option key={genre.name} value={genre.name}>{genre.name}</option>
                    ))}
                  </select>
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Festival (Optional)</label>
                  <select
                    value={formData.festival}
                    onChange={(e) => setFormData({...formData, festival: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                  >
                    <option value="">None</option>
                    {supportedFestivals.map(festival => (
                      <option key={festival.name} value={festival.name}>{festival.name}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Duration (seconds)</label>
                  <select
                    value={formData.duration}
                    onChange={(e) => setFormData({...formData, duration: parseInt(e.target.value)})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                  >
                    <option value={30}>30 seconds</option>
                    <option value={60}>1 minute</option>
                    <option value={90}>1.5 minutes</option>
                    <option value={120}>2 minutes</option>
                    <option value={180}>3 minutes</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Mood</label>
                <select
                  value={formData.mood}
                  onChange={(e) => setFormData({...formData, mood: e.target.value})}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
                >
                  <option value="happy">😊 Happy</option>
                  <option value="calm">😌 Calm</option>
                  <option value="exciting">🎉 Exciting</option>
                  <option value="mysterious">🔮 Mysterious</option>
                  <option value="motivational">💪 Motivational</option>
                  <option value="nostalgic">🌅 Nostalgic</option>
                  <option value="epic">⚡ Epic</option>
                  <option value="peaceful">🕊️ Peaceful</option>
                </select>
              </div>

              <div className="space-y-3">
                <div className="flex items-center">
                  <input
                    type="checkbox"
                    id="instrumental"
                    checked={formData.instrumental}
                    onChange={(e) => setFormData({...formData, instrumental: e.target.checked})}
                    className="h-4 w-4 text-orange-600 focus:ring-orange-500 border-gray-300 rounded"
                  />
                  <label htmlFor="instrumental" className="ml-2 text-sm text-gray-700">
                    Generate instrumental version
                  </label>
                </div>

                <div className="flex items-center">
                  <input
                    type="checkbox"
                    id="lyrics"
                    checked={formData.includeLyrics}
                    onChange={(e) => setFormData({...formData, includeLyrics: e.target.checked})}
                    className="h-4 w-4 text-orange-600 focus:ring-orange-500 border-gray-300 rounded"
                  />
                  <label htmlFor="lyrics" className="ml-2 text-sm text-gray-700">
                    Include lyrics generation
                  </label>
                </div>
              </div>
            </div>

            <div className="px-6 py-4 border-t border-gray-200 flex justify-end space-x-3">
              <button
                onClick={() => setShowGenerateForm(false)}
                className="px-4 py-2 text-gray-700 bg-gray-100 hover:bg-gray-200 rounded-lg text-sm font-medium"
              >
                Cancel
              </button>
              <button
                onClick={handleGenerate}
                disabled={!formData.prompt || isGenerating}
                className="px-6 py-2 bg-orange-600 hover:bg-orange-700 disabled:bg-gray-400 text-white rounded-lg text-sm font-medium flex items-center"
              >
                {isGenerating ? (
                  <>
                    <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent mr-2"></div>
                    Generating...
                  </>
                ) : (
                  <>🎵 Generate Music</>
                )}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Music Player Modal */}
      {showMusicPlayer && selectedMusic && (
        <MusicPlayerModal
          isOpen={showMusicPlayer}
          onClose={() => {
            setShowMusicPlayer(false);
            setSelectedMusic(null);
          }}
          music={selectedMusic}
          playlist={generations.filter(g => g.status === 'completed')}
          currentIndex={generations.filter(g => g.status === 'completed').findIndex(g => g.id === selectedMusic.id)}
          onNext={() => {
            const completedGenerations = generations.filter(g => g.status === 'completed');
            const currentIndex = completedGenerations.findIndex(g => g.id === selectedMusic.id);
            if (currentIndex < completedGenerations.length - 1) {
              setSelectedMusic(completedGenerations[currentIndex + 1]);
            }
          }}
          onPrevious={() => {
            const completedGenerations = generations.filter(g => g.status === 'completed');
            const currentIndex = completedGenerations.findIndex(g => g.id === selectedMusic.id);
            if (currentIndex > 0) {
              setSelectedMusic(completedGenerations[currentIndex - 1]);
            }
          }}
        />
      )}
    </div>
  );
}