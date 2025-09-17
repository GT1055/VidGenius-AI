'use client';

import { useState, useEffect } from 'react';
import { Menu, X, ChevronDown, Search, Bell, User, Settings } from 'lucide-react';

// Mobile Navigation Component
export function MobileNav({ isOpen, onToggle, menuItems }: {
  isOpen: boolean;
  onToggle: () => void;
  menuItems: Array<{ label: string; href: string; icon?: string; }>;
}) {
  return (
    <>
      {/* Mobile Menu Button */}
      <button
        onClick={onToggle}
        className="md:hidden fixed top-4 left-4 z-50 bg-white border border-gray-200 rounded-lg p-2 shadow-lg"
        aria-label="Toggle menu"
      >
        {isOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
      </button>

      {/* Mobile Overlay */}
      {isOpen && (
        <div
          className="md:hidden fixed inset-0 bg-black/50 z-40"
          onClick={onToggle}
        />
      )}

      {/* Mobile Sidebar */}
      <nav className={`md:hidden fixed top-0 left-0 h-full w-80 max-w-[85vw] bg-white z-50 transform transition-transform duration-300 shadow-xl ${
        isOpen ? 'translate-x-0' : '-translate-x-full'
      }`}>
        <div className="p-6 border-b border-gray-200">
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold">V</div>
            <div className="text-xl font-bold text-gray-900">VidGenius AI</div>
          </div>
        </div>

        <div className="p-4 space-y-2">
          {menuItems.map((item, index) => (
            <a
              key={index}
              href={item.href}
              className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-colors"
              onClick={onToggle}
            >
              {item.icon && <span className="text-lg">{item.icon}</span>}
              <span>{item.label}</span>
            </a>
          ))}
        </div>
      </nav>
    </>
  );
}

// Mobile Card Component
export function MobileCard({
  children,
  className = "",
  padding = "md",
  hoverable = true
}: {
  children: React.ReactNode;
  className?: string;
  padding?: "sm" | "md" | "lg";
  hoverable?: boolean;
}) {
  const paddingClasses = {
    sm: "p-3",
    md: "p-4",
    lg: "p-6"
  };

  return (
    <div className={`
      bg-white rounded-xl border border-gray-200 shadow-sm
      ${paddingClasses[padding]}
      ${hoverable ? 'hover:shadow-lg hover:scale-105 transition-all duration-200' : ''}
      ${className}
    `}>
      {children}
    </div>
  );
}

// Mobile Stats Grid
export function MobileStatsGrid({ stats }: {
  stats: Array<{
    label: string;
    value: string | number;
    change?: number;
    icon?: React.ReactNode;
    color?: string;
  }>;
}) {
  return (
    <div className="grid grid-cols-2 gap-3 sm:gap-4 md:grid-cols-4">
      {stats.map((stat, index) => (
        <MobileCard key={index} padding="sm" className="text-center">
          {stat.icon && (
            <div className={`w-10 h-10 mx-auto mb-2 rounded-lg flex items-center justify-center ${
              stat.color || 'bg-blue-100'
            }`}>
              {stat.icon}
            </div>
          )}
          <div className="text-lg sm:text-xl font-bold text-gray-900 mb-1">
            {stat.value}
          </div>
          <div className="text-xs sm:text-sm text-gray-600">
            {stat.label}
          </div>
          {stat.change && (
            <div className={`text-xs font-medium mt-1 ${
              stat.change > 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {stat.change > 0 ? '+' : ''}{stat.change}%
            </div>
          )}
        </MobileCard>
      ))}
    </div>
  );
}

// Mobile Button Component
export function MobileButton({
  children,
  variant = "primary",
  size = "md",
  fullWidth = false,
  loading = false,
  disabled = false,
  onClick,
  className = ""
}: {
  children: React.ReactNode;
  variant?: "primary" | "secondary" | "outline" | "ghost";
  size?: "sm" | "md" | "lg";
  fullWidth?: boolean;
  loading?: boolean;
  disabled?: boolean;
  onClick?: () => void;
  className?: string;
}) {
  const baseClasses = "font-semibold rounded-xl transition-all duration-200 flex items-center justify-center";

  const variantClasses = {
    primary: "bg-gradient-to-r from-blue-500 to-purple-600 text-white hover:from-blue-600 hover:to-purple-700 shadow-lg hover:shadow-xl",
    secondary: "bg-gray-100 text-gray-900 hover:bg-gray-200",
    outline: "border-2 border-gray-300 text-gray-700 hover:border-blue-500 hover:text-blue-600",
    ghost: "text-gray-700 hover:bg-gray-100"
  };

  const sizeClasses = {
    sm: "text-sm px-3 py-2",
    md: "text-base px-4 py-3",
    lg: "text-lg px-6 py-4"
  };

  return (
    <button
      onClick={onClick}
      disabled={disabled || loading}
      className={`
        ${baseClasses}
        ${variantClasses[variant]}
        ${sizeClasses[size]}
        ${fullWidth ? 'w-full' : ''}
        ${disabled || loading ? 'opacity-50 cursor-not-allowed' : 'hover:scale-105'}
        ${className}
      `}
    >
      {loading && (
        <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin mr-2" />
      )}
      {children}
    </button>
  );
}

// Mobile Input Component
export function MobileInput({
  label,
  type = "text",
  placeholder,
  value,
  onChange,
  error,
  icon,
  className = ""
}: {
  label?: string;
  type?: string;
  placeholder?: string;
  value?: string;
  onChange?: (e: React.ChangeEvent<HTMLInputElement>) => void;
  error?: string;
  icon?: React.ReactNode;
  className?: string;
}) {
  return (
    <div className={`space-y-2 ${className}`}>
      {label && (
        <label className="block text-sm font-medium text-gray-700">
          {label}
        </label>
      )}
      <div className="relative">
        {icon && (
          <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-gray-400">
            {icon}
          </div>
        )}
        <input
          type={type}
          placeholder={placeholder}
          value={value}
          onChange={onChange}
          className={`
            w-full rounded-lg border border-gray-300 px-4 py-3 text-base
            focus:ring-2 focus:ring-blue-500 focus:border-blue-500
            ${icon ? 'pl-10' : ''}
            ${error ? 'border-red-500 focus:ring-red-500 focus:border-red-500' : ''}
          `}
        />
      </div>
      {error && (
        <p className="text-sm text-red-600">{error}</p>
      )}
    </div>
  );
}

// Mobile Tab Component
export function MobileTabs({
  tabs,
  activeTab,
  onTabChange
}: {
  tabs: Array<{ id: string; label: string; count?: number; }>;
  activeTab: string;
  onTabChange: (tabId: string) => void;
}) {
  return (
    <div className="border-b border-gray-200 -mb-px">
      <nav className="-mb-px flex space-x-8 overflow-x-auto scrollbar-hide">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => onTabChange(tab.id)}
            className={`
              whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm transition-colors
              ${activeTab === tab.id
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }
            `}
          >
            {tab.label}
            {tab.count && (
              <span className={`ml-2 px-2 py-1 text-xs rounded-full ${
                activeTab === tab.id ? 'bg-blue-100 text-blue-600' : 'bg-gray-100 text-gray-600'
              }`}>
                {tab.count}
              </span>
            )}
          </button>
        ))}
      </nav>
    </div>
  );
}

// Mobile Video Card
export function MobileVideoCard({
  video,
  onOptimize,
  onAnalytics
}: {
  video: {
    id: string;
    title: string;
    thumbnail: string;
    views: number;
    likes: number;
    duration: string;
    publishedAt: string;
    viqScore: number;
    language: string;
  };
  onOptimize?: () => void;
  onAnalytics?: () => void;
}) {
  const formatNumber = (num: number) => {
    if (num >= 1000000) return `${(num / 1000000).toFixed(1)}M`;
    if (num >= 1000) return `${(num / 1000).toFixed(1)}K`;
    return num.toString();
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 60) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  return (
    <MobileCard className="space-y-3">
      <div className="flex space-x-3">
        <div className="relative flex-shrink-0">
          <img
            src={video.thumbnail}
            alt={video.title}
            className="w-24 h-16 object-cover rounded-lg"
          />
          <div className="absolute bottom-1 right-1 bg-black text-white text-xs px-1 rounded">
            {video.duration}
          </div>
        </div>

        <div className="flex-1 min-w-0">
          <h3 className="text-sm font-semibold text-gray-900 line-clamp-2 mb-1">
            {video.title}
          </h3>
          <div className="text-xs text-gray-500 space-y-1">
            <div>{video.publishedAt}</div>
            <div className="flex items-center space-x-3">
              <span>👁️ {formatNumber(video.views)}</span>
              <span>👍 {formatNumber(video.likes)}</span>
            </div>
          </div>
        </div>

        <div className="flex-shrink-0">
          <div className={`inline-block px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(video.viqScore)}`}>
            {video.viqScore}
          </div>
        </div>
      </div>

      <div className="flex space-x-2">
        <MobileButton
          size="sm"
          fullWidth
          onClick={onOptimize}
        >
          🚀 Optimize
        </MobileButton>
        <MobileButton
          size="sm"
          variant="outline"
          fullWidth
          onClick={onAnalytics}
        >
          📊 Analytics
        </MobileButton>
      </div>
    </MobileCard>
  );
}

// Mobile Header Component
export function MobileHeader({
  title,
  subtitle,
  actions,
  showBack = false,
  onBack
}: {
  title: string;
  subtitle?: string;
  actions?: React.ReactNode;
  showBack?: boolean;
  onBack?: () => void;
}) {
  return (
    <div className="bg-white border-b border-gray-200 px-4 py-3 sticky top-0 z-40">
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-3 min-w-0 flex-1">
          {showBack && (
            <button
              onClick={onBack}
              className="p-2 -ml-2 text-gray-600 hover:text-gray-900"
            >
              <ChevronDown className="w-5 h-5 rotate-90" />
            </button>
          )}
          <div className="min-w-0 flex-1">
            <h1 className="text-lg font-bold text-gray-900 truncate">{title}</h1>
            {subtitle && (
              <p className="text-sm text-gray-600 truncate">{subtitle}</p>
            )}
          </div>
        </div>
        {actions && (
          <div className="flex items-center space-x-2 ml-3">
            {actions}
          </div>
        )}
      </div>
    </div>
  );
}

// Mobile Bottom Navigation
export function MobileBottomNav({
  items,
  activeItem,
  onItemChange
}: {
  items: Array<{
    id: string;
    label: string;
    icon: React.ReactNode;
    badge?: number;
  }>;
  activeItem: string;
  onItemChange: (itemId: string) => void;
}) {
  return (
    <div className="md:hidden fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 px-4 py-2 z-40">
      <div className="flex items-center justify-around">
        {items.map((item) => (
          <button
            key={item.id}
            onClick={() => onItemChange(item.id)}
            className={`flex flex-col items-center space-y-1 px-3 py-2 rounded-lg transition-colors ${
              activeItem === item.id
                ? 'text-blue-600 bg-blue-50'
                : 'text-gray-600'
            }`}
          >
            <div className="relative">
              {item.icon}
              {item.badge && (
                <div className="absolute -top-2 -right-2 w-5 h-5 bg-red-500 text-white text-xs rounded-full flex items-center justify-center">
                  {item.badge}
                </div>
              )}
            </div>
            <span className="text-xs font-medium">{item.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
}

// Mobile Search Component
export function MobileSearch({
  onSearch,
  placeholder = "Search...",
  suggestions = []
}: {
  onSearch: (query: string) => void;
  placeholder?: string;
  suggestions?: string[];
}) {
  const [query, setQuery] = useState('');
  const [showSuggestions, setShowSuggestions] = useState(false);

  return (
    <div className="relative">
      <MobileInput
        type="text"
        placeholder={placeholder}
        value={query}
        onChange={(e) => {
          setQuery(e.target.value);
          setShowSuggestions(true);
        }}
        icon={<Search className="w-4 h-4" />}
      />

      {showSuggestions && suggestions.length > 0 && query && (
        <div className="absolute top-full left-0 right-0 mt-1 bg-white border border-gray-200 rounded-lg shadow-lg z-50">
          {suggestions
            .filter(suggestion => suggestion.toLowerCase().includes(query.toLowerCase()))
            .slice(0, 5)
            .map((suggestion, index) => (
              <button
                key={index}
                onClick={() => {
                  setQuery(suggestion);
                  setShowSuggestions(false);
                  onSearch(suggestion);
                }}
                className="w-full text-left px-4 py-3 hover:bg-gray-50 first:rounded-t-lg last:rounded-b-lg"
              >
                {suggestion}
              </button>
            ))}
        </div>
      )}
    </div>
  );
}