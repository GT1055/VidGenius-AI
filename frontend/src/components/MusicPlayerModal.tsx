'use client';

import { useState } from 'react';
import MusicPlayer from './MusicPlayer';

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

interface MusicPlayerModalProps {
  isOpen: boolean;
  onClose: () => void;
  music: MusicGeneration;
  playlist?: MusicGeneration[];
  currentIndex?: number;
  onNext?: () => void;
  onPrevious?: () => void;
}

export default function MusicPlayerModal({
  isOpen,
  onClose,
  music,
  playlist = [],
  currentIndex = 0,
  onNext,
  onPrevious
}: MusicPlayerModalProps) {
  const [showLyrics, setShowLyrics] = useState(false);
  const [showInfo, setShowInfo] = useState(false);

  if (!isOpen) return null;

  const hasPlaylist = playlist.length > 1;
  const canGoNext = hasPlaylist && currentIndex < playlist.length - 1;
  const canGoPrevious = hasPlaylist && currentIndex > 0;

  // Demo audio URL for testing (in production this would come from the API)
  const audioUrl = music.audioUrl || 'https://www.soundjay.com/misc/sounds/bell-ringing-05.wav';

  const getLyricsContent = () => {
    // Demo lyrics content (in production this would come from the API)
    return `
Verse 1:
दीपावली की खुशियां, घर घर में आई है
रोशनी का त्यौहार, सबके दिल में छाई है
दीप जलाकर मनाएं, खुशियों का ये दिन
मां लक्ष्मी की कृपा से, भर जाए जीवन

Chorus:
दीवाली दीवाली, खुशियों वाली
रंग बिरंगी रोशनी, सबको है प्यारी
दीवाली दीवाली, खुशियों वाली

Verse 2:
मिठाई और पटाखे, बच्चों की है खुशी
परिवार के साथ मिलकर, मनाते हैं सभी
प्रकाश फैलाए चारों ओर
अंधकार को दूर भगाए यह त्यौहार

(Chorus)
    `.trim();
  };

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto">
      <div className="flex items-center justify-center min-h-screen p-4">
        {/* Backdrop */}
        <div 
          className="fixed inset-0 bg-black bg-opacity-75 transition-opacity"
          onClick={onClose}
        />
        
        {/* Modal */}
        <div className="relative bg-gradient-to-br from-orange-50 to-red-50 rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-hidden">
          {/* Header */}
          <div className="bg-gradient-to-r from-orange-500 to-red-600 text-white p-6">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <h2 className="text-2xl font-bold mb-2">{music.title}</h2>
                <div className="flex items-center space-x-4 text-sm opacity-90">
                  <span>🌍 {music.language}</span>
                  <span>🎵 {music.genre}</span>
                  {music.festival && <span>🎉 {music.festival}</span>}
                  <span>😊 {music.mood}</span>
                </div>
              </div>
              
              <div className="flex items-center space-x-2">
                {hasPlaylist && (
                  <span className="bg-white bg-opacity-20 px-3 py-1 rounded-full text-sm">
                    {currentIndex + 1} of {playlist.length}
                  </span>
                )}
                
                <button
                  onClick={onClose}
                  className="p-2 hover:bg-white hover:bg-opacity-20 rounded-full transition-colors"
                >
                  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clipRule="evenodd" />
                  </svg>
                </button>
              </div>
            </div>
          </div>

          {/* Content */}
          <div className="flex flex-col lg:flex-row">
            {/* Left Panel - Player */}
            <div className="flex-1 p-6">
              <div className="flex justify-center mb-6">
                <MusicPlayer
                  audioUrl={audioUrl}
                  title={music.title}
                  artist={`${music.language} ${music.genre}`}
                  duration={music.duration}
                  autoPlay={true}
                  showWaveform={true}
                />
              </div>

              {/* Playlist Controls */}
              {hasPlaylist && (
                <div className="flex items-center justify-center space-x-4 mb-6">
                  <button
                    onClick={onPrevious}
                    disabled={!canGoPrevious}
                    className="p-3 bg-white rounded-full shadow-md hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <svg className="w-5 h-5 text-gray-700" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M15.707 15.707a1 1 0 01-1.414 0l-5-5a1 1 0 010-1.414l5-5a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 010 1.414zm-6 0a1 1 0 01-1.414 0l-5-5a1 1 0 010-1.414l5-5a1 1 0 011.414 1.414L5.414 10l4.293 4.293a1 1 0 010 1.414z" clipRule="evenodd" />
                    </svg>
                  </button>
                  
                  <button
                    onClick={onNext}
                    disabled={!canGoNext}
                    className="p-3 bg-white rounded-full shadow-md hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <svg className="w-5 h-5 text-gray-700" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0l5 5a1 1 0 010 1.414l-5 5a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414zm6 0a1 1 0 011.414 0l5 5a1 1 0 010 1.414l-5 5a1 1 0 01-1.414-1.414L14.586 10l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                    </svg>
                  </button>
                </div>
              )}

              {/* Action Buttons */}
              <div className="flex justify-center space-x-3">
                <button
                  onClick={() => setShowLyrics(!showLyrics)}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                    showLyrics
                      ? 'bg-orange-500 text-white'
                      : 'bg-white text-orange-600 hover:bg-orange-50'
                  }`}
                >
                  📝 Lyrics
                </button>
                
                <button
                  onClick={() => setShowInfo(!showInfo)}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                    showInfo
                      ? 'bg-orange-500 text-white'
                      : 'bg-white text-orange-600 hover:bg-orange-50'
                  }`}
                >
                  ℹ️ Info
                </button>
                
                <button className="px-4 py-2 bg-white text-green-600 hover:bg-green-50 rounded-lg text-sm font-medium transition-colors">
                  📥 Download
                </button>
                
                <button className="px-4 py-2 bg-white text-blue-600 hover:bg-blue-50 rounded-lg text-sm font-medium transition-colors">
                  📤 Share
                </button>
              </div>
            </div>

            {/* Right Panel - Lyrics/Info */}
            {(showLyrics || showInfo) && (
              <div className="lg:w-96 bg-white bg-opacity-60 backdrop-blur-sm p-6 border-l border-white border-opacity-30">
                {showLyrics && (
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900 mb-4">📝 Lyrics</h3>
                    <div className="bg-white rounded-lg p-4 max-h-96 overflow-y-auto">
                      <pre className="text-sm text-gray-700 whitespace-pre-wrap font-mono">
                        {getLyricsContent()}
                      </pre>
                    </div>
                  </div>
                )}

                {showInfo && (
                  <div className={showLyrics ? 'mt-6' : ''}>
                    <h3 className="text-lg font-semibold text-gray-900 mb-4">ℹ️ Music Info</h3>
                    <div className="bg-white rounded-lg p-4 space-y-3">
                      <div className="flex justify-between">
                        <span className="text-gray-600">Duration:</span>
                        <span className="font-medium">{music.duration} seconds</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-600">Created:</span>
                        <span className="font-medium">{music.createdAt}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-600">Status:</span>
                        <span className={`font-medium ${
                          music.status === 'completed' ? 'text-green-600' :
                          music.status === 'generating' ? 'text-blue-600' :
                          'text-red-600'
                        }`}>
                          {music.status}
                        </span>
                      </div>
                      
                      <div className="border-t pt-3 mt-3">
                        <h4 className="font-medium text-gray-900 mb-2">Cultural Context</h4>
                        <div className="text-sm text-gray-600 space-y-1">
                          <p>• Culturally appropriate for {music.language} audience</p>
                          <p>• Traditional {music.genre} elements incorporated</p>
                          {music.festival && <p>• Perfect for {music.festival} celebrations</p>}
                          <p>• {music.mood} mood and energy level</p>
                        </div>
                      </div>

                      <div className="border-t pt-3 mt-3">
                        <h4 className="font-medium text-gray-900 mb-2">Usage Guidelines</h4>
                        <div className="text-sm text-gray-600 space-y-1">
                          <p>• Suitable for educational content</p>
                          <p>• Family-friendly and culturally respectful</p>
                          <p>• Optimized for YouTube background music</p>
                          <p>• Copyright-free for commercial use</p>
                        </div>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}