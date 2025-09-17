// VidGenius AI Chrome Extension - Sidebar Script
// Handles sidebar functionality within YouTube Studio

document.addEventListener('DOMContentLoaded', function() {
    console.log('VidGenius sidebar loaded');
    
    // Initialize sidebar
    initializeSidebar();
    
    // Set up event listeners
    setupEventListeners();
    
    // Load initial data
    loadInitialData();
});

// State management
let currentVideoData = null;
let optimizationQueue = [];
let isProcessing = false;

// Initialize sidebar
function initializeSidebar() {
    // Check if we're in the context of YouTube Studio
    if (window.parent && window.parent.location.href.includes('studio.youtube.com')) {
        // We're embedded in YouTube Studio
        setupStudioIntegration();
    } else {
        // Show empty state
        showEmptyState();
    }
}

// Set up event listeners
function setupEventListeners() {
    // Close button
    document.getElementById('close-sidebar').addEventListener('click', closeSidebar);
    
    // Optimization buttons
    document.getElementById('optimize-title').addEventListener('click', () => optimizeElement('title'));
    document.getElementById('optimize-description').addEventListener('click', () => optimizeElement('description'));
    document.getElementById('generate-thumbnail').addEventListener('click', () => optimizeElement('thumbnail'));
    document.getElementById('optimize-tags').addEventListener('click', () => optimizeElement('tags'));
    
    // Bulk optimization buttons
    document.getElementById('bulk-optimize-channel').addEventListener('click', startBulkOptimization);
    document.getElementById('bulk-thumbnail').addEventListener('click', startBulkThumbnailGeneration);
    
    // Footer links
    document.getElementById('help-link').addEventListener('click', openHelpPage);
    document.getElementById('settings-link').addEventListener('click', openSettingsPage);
    document.getElementById('dashboard-link').addEventListener('click', openDashboard);
    
    // Listen for messages from content script
    window.addEventListener('message', handleMessage, false);
}

// Setup YouTube Studio integration
function setupStudioIntegration() {
    // Request video data from parent window
    if (window.parent) {
        window.parent.postMessage({
            action: 'requestVideoData',
            source: 'vidgenius-sidebar'
        }, '*');
    }
    
    // Start monitoring for video changes
    startVideoMonitoring();
}

// Handle messages from content script
function handleMessage(event) {
    if (event.data && event.data.source === 'vidgenius-content-script') {
        switch (event.data.action) {
            case 'videoDataUpdate':
                updateVideoData(event.data.videoData);
                break;
            case 'optimizationResult':
                handleOptimizationResult(event.data.result);
                break;
            case 'bulkProgressUpdate':
                updateBulkProgress(event.data.progress);
                break;
        }
    }
}

// Load initial data
async function loadInitialData() {
    try {
        // Load user stats
        await loadUserStats();
        
        // Load recent activity
        loadRecentActivity();
    } catch (error) {
        console.error('Error loading initial data:', error);
        showNotification('Failed to load user data', 'error');
    }
}

// Update video data
function updateVideoData(videoData) {
    if (!videoData) {
        showEmptyState();
        return;
    }
    
    currentVideoData = videoData;
    
    // Show video info section
    document.getElementById('empty-state').style.display = 'none';
    document.getElementById('video-info').style.display = 'block';
    document.getElementById('optimization-section').style.display = 'block';
    
    // Update video info
    document.getElementById('video-title').textContent = videoData.title || 'Untitled Video';
    document.getElementById('video-id').textContent = `Video ID: ${videoData.id}`;
    
    console.log('Video data updated:', videoData);
}

// Show empty state
function showEmptyState() {
    document.getElementById('video-info').style.display = 'none';
    document.getElementById('optimization-section').style.display = 'none';
    document.getElementById('empty-state').style.display = 'block';
}

// Optimize video element
async function optimizeElement(element) {
    if (!currentVideoData) {
        showNotification('No video data available', 'error');
        return;
    }
    
    const button = document.getElementById(`optimize-${element === 'thumbnail' ? 'generate-thumbnail' : `optimize-${element}`}`);
    if (!button) return;
    
    // Show loading state
    button.classList.add('loading');
    button.disabled = true;
    
    try {
        showNotification(`Optimizing ${element}...`, 'info');
        
        // Send optimization request to background script
        const response = await sendMessageToBackground('optimizeVideo', {
            videoId: currentVideoData.id,
            element: element,
            videoData: currentVideoData
        });
        
        if (response.success) {
            handleOptimizationSuccess(element, response.data);
            showNotification(`${element} optimized successfully!`, 'success');
            
            // Add to recent activity
            addToRecentActivity(`Optimized ${element}`, 'completed');
        } else {
            showNotification(`Failed to optimize ${element}: ${response.error}`, 'error');
            addToRecentActivity(`Optimize ${element}`, 'error');
        }
    } catch (error) {
        console.error('Optimization error:', error);
        showNotification(`Error optimizing ${element}`, 'error');
        addToRecentActivity(`Optimize ${element}`, 'error');
    } finally {
        // Remove loading state
        button.classList.remove('loading');
        button.disabled = false;
    }
}

// Handle optimization success
function handleOptimizationSuccess(element, data) {
    // Notify parent window to apply the optimization
    if (window.parent) {
        window.parent.postMessage({
            action: 'applyOptimization',
            source: 'vidgenius-sidebar',
            element: element,
            data: data
        }, '*');
    }
    
    // Update stats
    incrementStat(element);
}

// Start bulk optimization
async function startBulkOptimization() {
    if (isProcessing) {
        showNotification('Bulk optimization already in progress', 'info');
        return;
    }
    
    try {
        isProcessing = true;
        const button = document.getElementById('bulk-optimize-channel');
        button.classList.add('loading');
        button.disabled = true;
        
        showNotification('Starting bulk optimization...', 'info');
        
        // Request bulk optimization from background script
        const response = await sendMessageToBackground('bulkOptimize', {
            channelId: currentVideoData?.channelId
        });
        
        if (response.success) {
            showNotification('Bulk optimization started!', 'success');
            showProgressSection();
            addToRecentActivity('Bulk optimize channel', 'processing');
        } else {
            showNotification(`Bulk optimization failed: ${response.error}`, 'error');
            addToRecentActivity('Bulk optimize channel', 'error');
        }
    } catch (error) {
        console.error('Bulk optimization error:', error);
        showNotification('Error starting bulk optimization', 'error');
        addToRecentActivity('Bulk optimize channel', 'error');
    } finally {
        isProcessing = false;
        const button = document.getElementById('bulk-optimize-channel');
        button.classList.remove('loading');
        button.disabled = false;
    }
}

// Start bulk thumbnail generation
async function startBulkThumbnailGeneration() {
    if (isProcessing) {
        showNotification('Bulk operation already in progress', 'info');
        return;
    }
    
    try {
        isProcessing = true;
        const button = document.getElementById('bulk-thumbnail');
        button.classList.add('loading');
        button.disabled = true;
        
        showNotification('Starting bulk thumbnail generation...', 'info');
        
        const response = await sendMessageToBackground('bulkOptimize', {
            channelId: currentVideoData?.channelId,
            operation: 'thumbnails'
        });
        
        if (response.success) {
            showNotification('Bulk thumbnail generation started!', 'success');
            showProgressSection();
            addToRecentActivity('Generate all thumbnails', 'processing');
        } else {
            showNotification(`Bulk thumbnail generation failed: ${response.error}`, 'error');
            addToRecentActivity('Generate all thumbnails', 'error');
        }
    } catch (error) {
        console.error('Bulk thumbnail error:', error);
        showNotification('Error starting bulk thumbnail generation', 'error');
        addToRecentActivity('Generate all thumbnails', 'error');
    } finally {
        isProcessing = false;
        const button = document.getElementById('bulk-thumbnail');
        button.classList.remove('loading');
        button.disabled = false;
    }
}

// Load user stats
async function loadUserStats() {
    try {
        const response = await sendMessageToBackground('getAnalytics');
        
        if (response.success) {
            const stats = response.data;
            document.getElementById('videos-optimized').textContent = stats.videosOptimized || '0';
            document.getElementById('thumbnails-generated').textContent = stats.thumbnailsGenerated || '0';
            document.getElementById('performance-boost').textContent = `${stats.performanceBoost || 0}%`;
            document.getElementById('time-saved').textContent = `${stats.timeSaved || 0}h`;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
        // Set default values
        document.getElementById('videos-optimized').textContent = '0';
        document.getElementById('thumbnails-generated').textContent = '0';
        document.getElementById('performance-boost').textContent = '0%';
        document.getElementById('time-saved').textContent = '0h';
    }
}

// Load recent activity
function loadRecentActivity() {
    const activities = JSON.parse(localStorage.getItem('vidgenius-recent-activity') || '[]');
    
    if (activities.length > 0) {
        showProgressSection();
        const progressList = document.getElementById('progress-list');
        progressList.innerHTML = '';
        
        activities.slice(-5).reverse().forEach(activity => {
            addProgressItem(activity.action, activity.status, activity.timestamp);
        });
    }
}

// Add to recent activity
function addToRecentActivity(action, status) {
    const activities = JSON.parse(localStorage.getItem('vidgenius-recent-activity') || '[]');
    const activity = {
        action: action,
        status: status,
        timestamp: Date.now()
    };
    
    activities.push(activity);
    
    // Keep only last 50 activities
    if (activities.length > 50) {
        activities.splice(0, activities.length - 50);
    }
    
    localStorage.setItem('vidgenius-recent-activity', JSON.stringify(activities));
    
    // Update UI
    if (document.getElementById('progress-section').style.display !== 'none') {
        addProgressItem(action, status, activity.timestamp);
    }
}

// Show progress section
function showProgressSection() {
    document.getElementById('progress-section').style.display = 'block';
}

// Add progress item
function addProgressItem(action, status, timestamp) {
    const progressList = document.getElementById('progress-list');
    const item = document.createElement('div');
    item.className = 'progress-item';
    
    const timeAgo = formatTimeAgo(timestamp);
    
    item.innerHTML = `
        <span>${action}</span>
        <span class="progress-status status-${status}">${status}</span>
    `;
    
    progressList.insertBefore(item, progressList.firstChild);
    
    // Keep only last 5 items visible
    while (progressList.children.length > 5) {
        progressList.removeChild(progressList.lastChild);
    }
}

// Format time ago
function formatTimeAgo(timestamp) {
    const now = Date.now();
    const diff = now - timestamp;
    const minutes = Math.floor(diff / 60000);
    const hours = Math.floor(diff / 3600000);
    
    if (minutes < 1) return 'Just now';
    if (minutes === 1) return '1 minute ago';
    if (minutes < 60) return `${minutes} minutes ago`;
    if (hours === 1) return '1 hour ago';
    if (hours < 24) return `${hours} hours ago`;
    return 'Yesterday';
}

// Increment stat
function incrementStat(element) {
    let statElement;
    switch (element) {
        case 'thumbnail':
            statElement = document.getElementById('thumbnails-generated');
            break;
        case 'title':
        case 'description':
        case 'tags':
            statElement = document.getElementById('videos-optimized');
            break;
    }
    
    if (statElement) {
        const current = parseInt(statElement.textContent) || 0;
        statElement.textContent = (current + 1).toString();
    }
}

// Start video monitoring
function startVideoMonitoring() {
    // Monitor for changes in video data
    setInterval(() => {
        if (window.parent) {
            window.parent.postMessage({
                action: 'requestVideoData',
                source: 'vidgenius-sidebar'
            }, '*');
        }
    }, 5000); // Check every 5 seconds
}

// Close sidebar
function closeSidebar() {
    if (window.parent) {
        window.parent.postMessage({
            action: 'closeSidebar',
            source: 'vidgenius-sidebar'
        }, '*');
    }
}

// Open help page
function openHelpPage() {
    window.open('https://vidgenius.ai/help', '_blank');
}

// Open settings page
function openSettingsPage() {
    window.open('https://vidgenius.ai/settings', '_blank');
}

// Open dashboard
function openDashboard() {
    window.open('https://vidgenius.ai/dashboard', '_blank');
}

// Send message to background script
function sendMessageToBackground(action, data = null) {
    return new Promise((resolve) => {
        if (chrome && chrome.runtime && chrome.runtime.sendMessage) {
            chrome.runtime.sendMessage({
                action: action,
                data: data
            }, (response) => {
                if (chrome.runtime.lastError) {
                    console.error('Runtime error:', chrome.runtime.lastError);
                    resolve({ error: 'Extension communication error' });
                } else {
                    resolve(response || { error: 'No response received' });
                }
            });
        } else {
            // Fallback for when chrome.runtime is not available
            console.warn('Chrome runtime not available, using fallback');
            resolve({ error: 'Extension context not available' });
        }
    });
}

// Show notification
function showNotification(message, type = 'info') {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = `notification ${type}`;
    notification.classList.add('show');
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        notification.classList.remove('show');
    }, 5000);
}

// Handle optimization result
function handleOptimizationResult(result) {
    if (result.success) {
        showNotification('Optimization completed successfully!', 'success');
        addToRecentActivity(result.action, 'completed');
    } else {
        showNotification(`Optimization failed: ${result.error}`, 'error');
        addToRecentActivity(result.action, 'error');
    }
}

// Update bulk progress
function updateBulkProgress(progress) {
    showNotification(`Bulk operation progress: ${progress.completed}/${progress.total}`, 'info');
    
    if (progress.completed === progress.total) {
        showNotification('Bulk operation completed!', 'success');
        isProcessing = false;
    }
}

// Auto-refresh stats every 30 seconds
setInterval(() => {
    loadUserStats();
}, 30000);