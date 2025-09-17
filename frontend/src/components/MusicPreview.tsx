'use client';

import { useState, useRef, useEffect } from 'react';

interface MusicPreviewProps {
  audioUrl: string;
  title: string;
  duration?: number;
  size?: 'sm' | 'md' | 'lg';
  showProgress?: boolean;
  className?: string;
}

export default function MusicPreview({ 
  audioUrl, 
  title, 
  duration = 0, 
  size = 'md',
  showProgress = true,
  className = ''
}: MusicPreviewProps) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [totalDuration, setTotalDuration] = useState(duration);
  const [isLoading, setIsLoading] = useState(false);
  const audioRef = useRef<HTMLAudioElement>(null);

  const sizeClasses = {
    sm: 'w-8 h-8',
    md: 'w-10 h-10',
    lg: 'w-12 h-12'
  };

  const iconSizes = {
    sm: 'w-3 h-3',
    md: 'w-4 h-4',
    lg: 'w-5 h-5'
  };

  useEffect(() => {
    const audio = audioRef.current;
    if (!audio) return;

    const handleLoadedData = () => {
      setIsLoading(false);
      setTotalDuration(audio.duration);
    };

    const handleTimeUpdate = () => {
      setCurrentTime(audio.currentTime);
    };

    const handleEnded = () => {
      setIsPlaying(false);
      setCurrentTime(0);
    };

    const handleError = () => {
      setIsLoading(false);
      console.error('Error loading audio:', audioUrl);
    };

    audio.addEventListener('loadeddata', handleLoadedData);
    audio.addEventListener('timeupdate', handleTimeUpdate);
    audio.addEventListener('ended', handleEnded);
    audio.addEventListener('error', handleError);

    return () => {
      audio.removeEventListener('loadeddata', handleLoadedData);
      audio.removeEventListener('timeupdate', handleTimeUpdate);
      audio.removeEventListener('ended', handleEnded);
      audio.removeEventListener('error', handleError);
    };
  }, [audioUrl]);

  const togglePlayPause = () => {
    const audio = audioRef.current;
    if (!audio) return;

    if (isPlaying) {
      audio.pause();
      setIsPlaying(false);
    } else {
      setIsLoading(true);
      audio.play().then(() => {
        setIsLoading(false);
        setIsPlaying(true);
      }).catch(() => {
        setIsLoading(false);
      });
    }
  };

  const progressPercentage = totalDuration ? (currentTime / totalDuration) * 100 : 0;

  return (
    <div className={`inline-flex items-center ${className}`}>
      <audio ref={audioRef} src={audioUrl} preload="metadata" />
      
      <div className="relative">
        <button
          onClick={togglePlayPause}
          className={`${sizeClasses[size]} bg-gradient-to-r from-orange-500 to-red-600 hover:from-orange-600 hover:to-red-700 text-white rounded-full flex items-center justify-center transition-all duration-200 shadow-sm hover:shadow-md`}
          title={isPlaying ? 'Pause' : 'Play'}
        >
          {isLoading ? (
            <div className={`${iconSizes[size]} border-2 border-white border-t-transparent rounded-full animate-spin`} />
          ) : isPlaying ? (
            <svg className={iconSizes[size]} fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zM7 8a1 1 0 012 0v4a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v4a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
            </svg>
          ) : (
            <svg className={iconSizes[size]} fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
            </svg>
          )}
        </button>

        {/* Progress Ring */}
        {showProgress && isPlaying && (
          <svg 
            className={`absolute inset-0 ${sizeClasses[size]} -rotate-90 pointer-events-none`}
            viewBox="0 0 36 36"
          >
            <circle
              cx="18"
              cy="18"
              r="16"
              fill="none"
              stroke="rgba(255, 255, 255, 0.3)"
              strokeWidth="2"
            />
            <circle
              cx="18"
              cy="18"
              r="16"
              fill="none"
              stroke="white"
              strokeWidth="2"
              strokeDasharray={`${progressPercentage} 100`}
              strokeLinecap="round"
              className="transition-all duration-300"
            />
          </svg>
        )}
      </div>

      {/* Audio Visualization (Mini Bars) */}
      {isPlaying && (
        <div className="ml-2 flex items-center space-x-px">
          {Array.from({ length: 3 }).map((_, i) => (
            <div
              key={i}
              className="w-1 bg-gradient-to-t from-orange-400 to-red-500 rounded-full animate-pulse"
              style={{
                height: `${Math.random() * 12 + 4}px`,
                animationDelay: `${i * 100}ms`,
                animationDuration: '0.8s'
              }}
            />
          ))}
        </div>
      )}
    </div>
  );
}