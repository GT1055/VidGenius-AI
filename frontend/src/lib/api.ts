// API client for VidGenius AI Backend
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

class APIClient {
  private baseUrl: string;

  constructor(baseUrl: string = API_BASE_URL) {
    this.baseUrl = baseUrl;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    
    const config: RequestInit = {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      return data;
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Bulk Operations APIs
  async startBulkOperation(data: {
    operation_type: string;
    video_ids: string[];
    parameters: Record<string, any>;
    ai_enhancement?: boolean;
  }) {
    return this.request('/api/v1/bulk-operations/execute', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async getBulkOperationStatus(operationId: string) {
    return this.request(`/api/v1/bulk-operations/${operationId}/status`);
  }

  async cancelBulkOperation(operationId: string) {
    return this.request(`/api/v1/bulk-operations/${operationId}/cancel`, {
      method: 'POST',
    });
  }

  // SEO Operations
  async bulkSEOOptimization(data: {
    video_ids: string[];
    optimization_config: {
      target_keywords?: string[];
      platforms?: string[];
      optimization_level?: string;
      localization?: {
        target_regions?: string[];
        cultural_adaptation?: boolean;
        festival_optimization?: boolean;
      };
      competition_analysis?: boolean;
      trending_integration?: boolean;
      ai_enhancement?: boolean;
    };
  }) {
    return this.request('/api/v1/seo/bulk-optimize', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  // Playlist Operations
  async createOptimizedPlaylist(data: {
    playlist_config: {
      name: string;
      description?: string;
      privacy?: 'public' | 'unlisted' | 'private';
      target_audience?: string;
      category?: string;
      language?: string;
    };
    video_ids: string[];
    ai_optimize?: boolean;
  }) {
    return this.request('/api/v1/playlists/create-optimized', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async bulkPlaylistOperations(data: {
    playlists_config: Array<{
      name: string;
      video_ids: string[];
      ai_optimize?: boolean;
      [key: string]: any;
    }>;
    operation_type?: 'create' | 'update' | 'optimize';
  }) {
    return this.request('/api/v1/playlists/bulk-operations', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  // A/B Testing APIs
  async createABTest(data: {
    test_config: {
      name: string;
      test_duration_days: number;
      traffic_split_percentage: number;
      success_metric: string;
    };
    video_ids: string[];
    test_variants: Array<{
      name: string;
      configuration: Record<string, any>;
    }>;
  }) {
    return this.request('/api/v1/ab-testing/create', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async getABTestResults(testId: string) {
    return this.request(`/api/v1/ab-testing/${testId}/results`);
  }

  async stopABTest(testId: string) {
    return this.request(`/api/v1/ab-testing/${testId}/stop`, {
      method: 'POST',
    });
  }

  // Video Management APIs
  async getVideos(filters?: {
    language?: string;
    platform?: string;
    date_range?: string;
  }) {
    const params = new URLSearchParams();
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        if (value) params.append(key, value);
      });
    }
    
    return this.request(`/api/v1/videos?${params.toString()}`);
  }

  async getVideoMetadata(videoId: string) {
    return this.request(`/api/v1/videos/${videoId}/metadata`);
  }

  async updateVideoMetadata(videoId: string, data: {
    title?: string;
    description?: string;
    tags?: string[];
    thumbnail?: string;
  }) {
    return this.request(`/api/v1/videos/${videoId}/metadata`, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  }

  // Analytics APIs
  async getAnalytics(params: {
    video_ids?: string[];
    date_range?: string;
    metrics?: string[];
  }) {
    const searchParams = new URLSearchParams();
    Object.entries(params).forEach(([key, value]) => {
      if (Array.isArray(value)) {
        value.forEach(v => searchParams.append(key, v));
      } else if (value) {
        searchParams.append(key, value);
      }
    });

    return this.request(`/api/v1/analytics?${searchParams.toString()}`);
  }

  // Keyword Research APIs
  async extractKeywords(data: {
    content: string;
    language: string;
    max_keywords?: number;
  }) {
    return this.request('/api/v1/keywords/extract', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async getTrendingKeywords(params: {
    region?: string;
    category?: string;
    language?: string;
  }) {
    const searchParams = new URLSearchParams();
    Object.entries(params).forEach(([key, value]) => {
      if (value) searchParams.append(key, value);
    });

    return this.request(`/api/v1/keywords/trending?${searchParams.toString()}`);
  }

  // Competition Analysis APIs
  async analyzeCompetition(data: {
    competitor_channels: string[];
    analysis_type: 'content' | 'seo' | 'performance';
    target_keywords?: string[];
  }) {
    return this.request('/api/v1/competition/analyze', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  // AI Content Generation APIs
  async generateAIContent(data: {
    content_type: 'title' | 'description' | 'tags' | 'thumbnail';
    context: {
      existing_content?: string;
      target_keywords?: string[];
      language: string;
      platform: string;
      audience?: string;
    };
    preferences?: {
      tone?: string;
      length?: string;
      style?: string;
    };
  }) {
    return this.request('/api/v1/ai/generate-content', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }
}

// Create and export a singleton instance
export const apiClient = new APIClient();

// Export types for better TypeScript support
export interface BulkOperationResponse {
  success: boolean;
  operation_id: string;
  message: string;
  estimated_completion_time?: string;
}

export interface BulkOperationStatus {
  operation_id: string;
  status: 'pending' | 'processing' | 'completed' | 'failed' | 'cancelled';
  progress: number;
  processed_videos: number;
  total_videos: number;
  successful_operations: number;
  failed_operations: number;
  current_video?: string;
  estimated_completion?: string;
  errors?: string[];
  results_preview?: any;
}

export interface SEOOptimizationResult {
  success: boolean;
  processed_count: number;
  successful_count: number;
  failed_count: number;
  successful_optimizations: Array<{
    video_id: string;
    seo_score: number;
    score_improvement: number;
    optimized_title: string;
    optimized_description: string;
    new_tags: string[];
    suggested_hashtags: string[];
  }>;
  aggregate_metrics: {
    average_score_improvement: number;
    total_score_improvement: number;
    optimization_coverage: number;
    estimated_performance_boost: {
      views_increase: string;
      engagement_boost: string;
      search_ranking_improvement: string;
    };
  };
}

export interface PlaylistCreationResult {
  success: boolean;
  playlist_id: string;
  playlist_name: string;
  playlist_description: string;
  video_count: number;
  optimized_video_order: string[];
  playlist_metrics: {
    total_duration_minutes: number;
    total_views: number;
    average_engagement: number;
    estimated_watch_time: string;
  };
  seo_benefits: {
    playlist_seo_score: number;
    keyword_optimization: string;
    audience_targeting: string;
    discovery_potential: string;
  };
}

export default apiClient;