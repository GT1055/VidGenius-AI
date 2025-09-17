'use client';

import { useState } from 'react';

interface AIContentModalProps {
  isOpen: boolean;
  onClose: () => void;
  onGenerate: (data: GenerationRequest) => void;
}

interface GenerationRequest {
  topic: string;
  languages: string[];
  contentType: 'titles' | 'descriptions' | 'tags' | 'ideas';
  count: number;
  niche: string;
}

interface GeneratedContent {
  english?: string[];
  hindi?: string[];
  punjabi?: string[];
  tamil?: string[];
  telugu?: string[];
  bengali?: string[];
  gujarati?: string[];
  marathi?: string[];
  kannada?: string[];
}

export default function AIContentModal({ isOpen, onClose, onGenerate }: AIContentModalProps) {
  const [topic, setTopic] = useState('nursery rhymes for kids');
  const [selectedLanguages, setSelectedLanguages] = useState<string[]>(['english', 'hindi', 'punjabi']);
  const [contentType, setContentType] = useState<'titles' | 'descriptions' | 'tags' | 'ideas'>('titles');
  const [count, setCount] = useState(3);
  const [niche, setNiche] = useState('nursery_rhymes');
  const [isGenerating, setIsGenerating] = useState(false);
  const [generatedContent, setGeneratedContent] = useState<GeneratedContent>({});

  const languages = [
    { code: 'english', name: 'English', flag: '🇺🇸' },
    { code: 'hindi', name: 'हिंदी', flag: '🇮🇳' },
    { code: 'punjabi', name: 'ਪੰਜਾਬੀ', flag: '🇮🇳' },
    { code: 'tamil', name: 'தமிழ்', flag: '🇮🇳' },
    { code: 'telugu', name: 'తెలుగు', flag: '🇮🇳' },
    { code: 'bengali', name: 'বাংলা', flag: '🇮🇳' },
    { code: 'gujarati', name: 'ગુજરાતી', flag: '🇮🇳' },
    { code: 'marathi', name: 'मराठी', flag: '🇮🇳' }
  ];

  const niches = [
    { value: 'nursery_rhymes', label: 'Nursery Rhymes' },
    { value: 'educational', label: 'Educational' },
    { value: 'entertainment', label: 'Entertainment' },
    { value: 'cooking', label: 'Cooking' },
    { value: 'technology', label: 'Technology' },
    { value: 'fitness', label: 'Fitness' },
    { value: 'travel', label: 'Travel' },
    { value: 'music', label: 'Music' }
  ];

  const handleLanguageToggle = (langCode: string) => {
    if (selectedLanguages.includes(langCode)) {
      setSelectedLanguages(selectedLanguages.filter(l => l !== langCode));
    } else {
      setSelectedLanguages([...selectedLanguages, langCode]);
    }
  };

  const handleGenerate = async () => {
    if (selectedLanguages.length === 0) {
      alert('Please select at least one language');
      return;
    }

    setIsGenerating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/ai/generate-titles`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          topic,
          languages: selectedLanguages,
          count
        })
      });

      const data = await response.json();
      if (data.success) {
        setGeneratedContent(data.titles);
      }
    } catch (error) {
      console.error('Error generating content:', error);
      alert('Error generating content. Please try again.');
    }
    setIsGenerating(false);
  };

  const copyToClipboard = (text: string) => {
    navigator.clipboard.writeText(text);
    // Could add a toast notification here
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl w-full max-w-4xl max-h-[90vh] overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">🤖 AI Content Generator</h2>
            <p className="text-sm text-gray-600">Generate multilingual YouTube content with AI</p>
          </div>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600 text-2xl font-bold"
          >
            ×
          </button>
        </div>

        <div className="flex h-[calc(90vh-120px)]">
          {/* Left Panel - Configuration */}
          <div className="w-1/2 p-6 border-r overflow-y-auto">
            {/* Topic Input */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Topic / Subject
              </label>
              <input
                type="text"
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="e.g., nursery rhymes for kids"
              />
            </div>

            {/* Content Type */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Content Type
              </label>
              <select
                value={contentType}
                onChange={(e) => setContentType(e.target.value as any)}
                className="w-full border border-gray-300 rounded-lg px-3 py-2"
              >
                <option value="titles">Video Titles</option>
                <option value="descriptions">Descriptions</option>
                <option value="tags">Tags</option>
                <option value="ideas">Content Ideas</option>
              </select>
            </div>

            {/* Niche Selection */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Niche Category
              </label>
              <select
                value={niche}
                onChange={(e) => setNiche(e.target.value)}
                className="w-full border border-gray-300 rounded-lg px-3 py-2"
              >
                {niches.map(n => (
                  <option key={n.value} value={n.value}>{n.label}</option>
                ))}
              </select>
            </div>

            {/* Count */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Number of Results
              </label>
              <select
                value={count}
                onChange={(e) => setCount(Number(e.target.value))}
                className="w-full border border-gray-300 rounded-lg px-3 py-2"
              >
                <option value={3}>3</option>
                <option value={5}>5</option>
                <option value={10}>10</option>
              </select>
            </div>

            {/* Language Selection */}
            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Languages ({selectedLanguages.length} selected)
              </label>
              <div className="grid grid-cols-2 gap-2 max-h-48 overflow-y-auto">
                {languages.map(lang => (
                  <label key={lang.code} className="flex items-center space-x-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={selectedLanguages.includes(lang.code)}
                      onChange={() => handleLanguageToggle(lang.code)}
                      className="rounded border-gray-300"
                    />
                    <span className="text-lg">{lang.flag}</span>
                    <span className="text-sm">{lang.name}</span>
                  </label>
                ))}
              </div>
            </div>

            {/* Generate Button */}
            <button
              onClick={handleGenerate}
              disabled={isGenerating || selectedLanguages.length === 0}
              className="w-full bg-blue-600 hover:bg-blue-700 text-white py-3 rounded-lg font-medium disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isGenerating ? '🤖 Generating...' : `🚀 Generate ${contentType.toUpperCase()}`}
            </button>
          </div>

          {/* Right Panel - Results */}
          <div className="w-1/2 p-6 overflow-y-auto">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Generated Results</h3>
            
            {Object.keys(generatedContent).length === 0 ? (
              <div className="text-center text-gray-500 mt-20">
                <div className="text-6xl mb-4">🤖</div>
                <p>Configure your settings and click "Generate" to create AI content</p>
              </div>
            ) : (
              <div className="space-y-6">
                {Object.entries(generatedContent).map(([language, content]) => (
                  <div key={language} className="border border-gray-200 rounded-lg p-4">
                    <div className="flex items-center justify-between mb-3">
                      <h4 className="font-medium text-gray-900 capitalize flex items-center space-x-2">
                        <span>{languages.find(l => l.code === language)?.flag}</span>
                        <span>{language}</span>
                      </h4>
                      <span className="text-xs text-gray-500">{content?.length} results</span>
                    </div>
                    
                    <div className="space-y-2">
                      {content?.map((item, index) => (
                        <div key={index} className="bg-gray-50 p-3 rounded group">
                          <p className="text-sm text-gray-800 mb-2">{item}</p>
                          <button
                            onClick={() => copyToClipboard(item)}
                            className="text-xs text-blue-600 hover:text-blue-800 opacity-0 group-hover:opacity-100 transition-opacity"
                          >
                            📋 Copy
                          </button>
                        </div>
                      )) || []}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}