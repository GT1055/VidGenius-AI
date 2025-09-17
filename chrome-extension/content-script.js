// VidGenius AI Chrome Extension - Content Script for YouTube Studio
// Injects VidGenius features directly into YouTube Studio interface

(function() {
    'use strict';
    
    console.log('VidGenius AI Content Script loaded');
    
    // Configuration
    const VIDGENIUS_SIDEBAR_ID = 'vidgenius-sidebar';
    const VIDGENIUS_PANEL_ID = 'vidgenius-optimization-panel';
    
    // State management
    let sidebarOpen = false;
    let currentVideoData = null;
    let observerSetup = false;
    
    // Initialize when page loads
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initialize);
    } else {
        initialize();
    }
    
    function initialize() {
        console.log('Initializing VidGenius on YouTube Studio');
        
        // Wait for YouTube Studio to load
        waitForStudioLoad().then(() => {
            setupVidGeniusIntegration();
            observePageChanges();
        });
    }
    
    // Wait for YouTube Studio interface to load
    function waitForStudioLoad() {
        return new Promise((resolve) => {
            const checkStudio = () => {
                const studioApp = document.querySelector('ytcp-app');
                const channelContainer = document.querySelector('ytcp-channel-container');
                
                if (studioApp && channelContainer) {
                    console.log('YouTube Studio loaded');
                    resolve();
                } else {
                    setTimeout(checkStudio, 500);
                }
            };
            checkStudio();
        });
    }
    
    // Set up VidGenius integration
    function setupVidGeniusIntegration() {
        // Add VidGenius button to navigation
        addVidGeniusButton();
        
        // Monitor for video editor pages
        monitorVideoPages();
        
        // Add optimization overlay
        createOptimizationOverlay();
        
        // Set up message listener
        setupMessageListener();
    }
    
    // Add VidGenius button to YouTube Studio navigation
    function addVidGeniusButton() {
        const navigationMenu = document.querySelector('ytcp-navigation-menu');
        if (!navigationMenu || document.querySelector('#vidgenius-nav-button')) return;
        
        const vidgeniusButton = document.createElement('div');
        vidgeniusButton.id = 'vidgenius-nav-button';
        vidgeniusButton.className = 'ytcp-navigation-item';
        vidgeniusButton.innerHTML = `
            <div class="ytcp-navigation-item-content">
                <ytcp-icon class="ytcp-navigation-item-icon">
                    <yt-icon style="color: #ff6b35;">
                        <svg viewBox="0 0 24 24" fill="currentColor" width="24" height="24">
                            <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>
                        </svg>
                    </yt-icon>
                </ytcp-icon>
                <span class="ytcp-navigation-item-label">VidGenius AI</span>
            </div>
        `;
        
        vidgeniusButton.style.cursor = 'pointer';
        vidgeniusButton.addEventListener('click', () => {
            toggleSidebar();
        });
        
        // Insert after Analytics item
        const analyticsItem = document.querySelector('ytcp-navigation-menu a[href*="analytics"]');
        if (analyticsItem && analyticsItem.parentNode) {
            analyticsItem.parentNode.insertBefore(vidgeniusButton, analyticsItem.nextSibling);
        } else {
            navigationMenu.appendChild(vidgeniusButton);
        }
    }
    
    // Monitor for video editing pages
    function monitorVideoPages() {
        const checkVideoPage = () => {
            const currentUrl = window.location.href;
            
            // Check if we're on a video editing page
            if (currentUrl.includes('/video/') && currentUrl.includes('/edit')) {
                const videoId = extractVideoId(currentUrl);
                if (videoId && videoId !== currentVideoData?.id) {
                    loadVideoData(videoId);
                    addOptimizationButtons();
                }
            }
        };
        
        // Initial check
        checkVideoPage();
        
        // Monitor URL changes
        let lastUrl = location.href;
        new MutationObserver(() => {
            const url = location.href;
            if (url !== lastUrl) {
                lastUrl = url;
                setTimeout(checkVideoPage, 1000); // Delay to let page load
            }
        }).observe(document, { subtree: true, childList: true });
    }
    
    // Extract video ID from URL
    function extractVideoId(url) {
        const match = url.match(/\/video\/([a-zA-Z0-9_-]+)/);
        return match ? match[1] : null;
    }
    
    // Load video data
    async function loadVideoData(videoId) {
        try {
            // Get video data from YouTube Studio DOM
            const titleElement = document.querySelector('ytcp-video-title input, ytcp-video-title textarea');
            const descriptionElement = document.querySelector('ytcp-video-description textarea');
            const thumbnailElements = document.querySelectorAll('ytcp-thumbnail-picker ytcp-thumbnail');
            
            currentVideoData = {
                id: videoId,
                title: titleElement?.value || '',
                description: descriptionElement?.value || '',
                thumbnails: Array.from(thumbnailElements).map(thumb => ({
                    url: thumb.querySelector('img')?.src,
                    selected: thumb.hasAttribute('selected')
                }))
            };
            
            console.log('Loaded video data:', currentVideoData);
        } catch (error) {
            console.error('Error loading video data:', error);
        }
    }
    
    // Add optimization buttons to video editor
    function addOptimizationButtons() {
        // Add to title section
        addOptimizeButton('title', 'Optimize Title', () => {
            optimizeVideoElement('title');
        });
        
        // Add to description section
        addOptimizeButton('description', 'Optimize Description', () => {
            optimizeVideoElement('description');
        });
        
        // Add to thumbnail section
        addOptimizeButton('thumbnail', 'Generate Thumbnail', () => {
            generateThumbnail();
        });
    }
    
    // Add individual optimize button
    function addOptimizeButton(section, text, onClick) {
        const sectionSelector = {
            title: 'ytcp-video-title',
            description: 'ytcp-video-description', 
            thumbnail: 'ytcp-thumbnail-picker'
        };
        
        const container = document.querySelector(sectionSelector[section]);
        if (!container || container.querySelector('.vidgenius-optimize-btn')) return;
        
        const button = document.createElement('button');
        button.className = 'vidgenius-optimize-btn';
        button.innerHTML = `
            <span style="color: #ff6b35; font-weight: 500;">✨ ${text}</span>
        `;
        button.style.cssText = `
            background: white;
            border: 2px solid #ff6b35;
            border-radius: 4px;
            padding: 8px 16px;
            margin: 8px 0;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.2s;
        `;
        
        button.addEventListener('mouseover', () => {
            button.style.backgroundColor = '#ff6b35';
            button.querySelector('span').style.color = 'white';
        });
        
        button.addEventListener('mouseout', () => {
            button.style.backgroundColor = 'white';
            button.querySelector('span').style.color = '#ff6b35';
        });
        
        button.addEventListener('click', onClick);
        
        container.appendChild(button);
    }
    
    // Optimize video element (title, description, etc.)
    async function optimizeVideoElement(element) {
        if (!currentVideoData) {
            showNotification('Please wait for video data to load', 'warning');
            return;
        }
        
        showNotification(`Optimizing ${element}...`, 'info');
        
        try {
            const response = await sendMessageToBackground('optimizeVideo', {
                videoId: currentVideoData.id,
                element: element,
                currentValue: currentVideoData[element],
                videoData: currentVideoData
            });
            
            if (response.success) {
                applyOptimization(element, response.data);
                showNotification(`${element} optimized successfully!`, 'success');
            } else {
                showNotification(`Failed to optimize ${element}: ${response.error}`, 'error');
            }
        } catch (error) {
            console.error('Optimization error:', error);
            showNotification(`Error optimizing ${element}`, 'error');
        }
    }
    
    // Apply optimization to the page
    function applyOptimization(element, data) {
        switch (element) {
            case 'title':
                const titleInput = document.querySelector('ytcp-video-title input, ytcp-video-title textarea');
                if (titleInput) {
                    titleInput.value = data.optimized_title;
                    titleInput.dispatchEvent(new Event('input', { bubbles: true }));
                }
                break;
                
            case 'description':
                const descInput = document.querySelector('ytcp-video-description textarea');
                if (descInput) {
                    descInput.value = data.optimized_description;
                    descInput.dispatchEvent(new Event('input', { bubbles: true }));
                }
                break;
        }
    }
    
    // Generate thumbnail
    async function generateThumbnail() {
        if (!currentVideoData) {
            showNotification('Please wait for video data to load', 'warning');
            return;
        }
        
        showNotification('Generating AI thumbnail...', 'info');
        
        try {
            const response = await sendMessageToBackground('optimizeVideo', {
                videoId: currentVideoData.id,
                element: 'thumbnail',
                videoData: currentVideoData
            });
            
            if (response.success) {
                showThumbnailPreview(response.data.thumbnail_url);
                showNotification('Thumbnail generated successfully!', 'success');
            } else {
                showNotification(`Failed to generate thumbnail: ${response.error}`, 'error');
            }
        } catch (error) {
            console.error('Thumbnail generation error:', error);
            showNotification('Error generating thumbnail', 'error');
        }
    }
    
    // Show thumbnail preview
    function showThumbnailPreview(thumbnailUrl) {
        const modal = document.createElement('div');
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.8);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 10000;
        `;
        
        modal.innerHTML = `
            <div style="background: white; padding: 20px; border-radius: 8px; max-width: 600px;">
                <h3>Generated Thumbnail Preview</h3>
                <img src="${thumbnailUrl}" style="width: 100%; border-radius: 4px; margin: 16px 0;">
                <div style="text-align: right;">
                    <button id="close-preview" style="padding: 8px 16px; background: #ccc; border: none; border-radius: 4px; margin-right: 8px; cursor: pointer;">Close</button>
                    <button id="use-thumbnail" style="padding: 8px 16px; background: #ff6b35; color: white; border: none; border-radius: 4px; cursor: pointer;">Use This Thumbnail</button>
                </div>
            </div>
        `;
        
        modal.querySelector('#close-preview').addEventListener('click', () => {
            document.body.removeChild(modal);
        });
        
        modal.querySelector('#use-thumbnail').addEventListener('click', () => {
            // TODO: Implement thumbnail upload functionality
            showNotification('Thumbnail upload feature coming soon!', 'info');
            document.body.removeChild(modal);
        });
        
        document.body.appendChild(modal);
    }
    
    // Create optimization overlay/sidebar
    function createOptimizationOverlay() {
        if (document.querySelector('#' + VIDGENIUS_SIDEBAR_ID)) return;
        
        const sidebar = document.createElement('div');
        sidebar.id = VIDGENIUS_SIDEBAR_ID;
        sidebar.style.cssText = `
            position: fixed;
            top: 0;
            right: -400px;
            width: 400px;
            height: 100vh;
            background: white;
            border-left: 3px solid #ff6b35;
            box-shadow: -4px 0 20px rgba(0,0,0,0.1);
            z-index: 9999;
            transition: right 0.3s ease;
            overflow-y: auto;
            font-family: Roboto, sans-serif;
        `;
        
        sidebar.innerHTML = `
            <div style="padding: 20px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; border-bottom: 2px solid #ff6b35; padding-bottom: 16px;">
                    <h2 style="margin: 0; color: #ff6b35; font-size: 20px;">VidGenius AI</h2>
                    <button id="close-sidebar" style="background: none; border: none; font-size: 24px; cursor: pointer; color: #666;">×</button>
                </div>
                <div id="sidebar-content">
                    <p style="color: #666; text-align: center; margin: 40px 0;">
                        Navigate to a video editor to see optimization options.
                    </p>
                </div>
            </div>
        `;
        
        sidebar.querySelector('#close-sidebar').addEventListener('click', closeSidebar);
        document.body.appendChild(sidebar);
    }
    
    // Toggle sidebar
    function toggleSidebar() {
        const sidebar = document.querySelector('#' + VIDGENIUS_SIDEBAR_ID);
        if (!sidebar) return;
        
        if (sidebarOpen) {
            closeSidebar();
        } else {
            openSidebar();
        }
    }
    
    // Open sidebar
    function openSidebar() {
        const sidebar = document.querySelector('#' + VIDGENIUS_SIDEBAR_ID);
        if (sidebar) {
            sidebar.style.right = '0px';
            sidebarOpen = true;
            updateSidebarContent();
        }
    }
    
    // Close sidebar
    function closeSidebar() {
        const sidebar = document.querySelector('#' + VIDGENIUS_SIDEBAR_ID);
        if (sidebar) {
            sidebar.style.right = '-400px';
            sidebarOpen = false;
        }
    }
    
    // Update sidebar content based on current page
    function updateSidebarContent() {
        const content = document.querySelector('#sidebar-content');
        if (!content) return;
        
        if (currentVideoData) {
            content.innerHTML = `
                <div style="margin-bottom: 20px;">
                    <h3 style="color: #333; margin-bottom: 12px;">Video Optimization</h3>
                    <p style="color: #666; font-size: 14px; margin-bottom: 16px;">Current video: <strong>${currentVideoData.title || 'Untitled'}</strong></p>
                    
                    <button class="sidebar-btn" onclick="optimizeVideoElement('title')" style="width: 100%; padding: 12px; background: #ff6b35; color: white; border: none; border-radius: 4px; margin-bottom: 8px; cursor: pointer; font-size: 14px;">
                        ✨ Optimize Title
                    </button>
                    
                    <button class="sidebar-btn" onclick="optimizeVideoElement('description')" style="width: 100%; padding: 12px; background: #ff6b35; color: white; border: none; border-radius: 4px; margin-bottom: 8px; cursor: pointer; font-size: 14px;">
                        📝 Optimize Description
                    </button>
                    
                    <button class="sidebar-btn" onclick="generateThumbnail()" style="width: 100%; padding: 12px; background: #ff6b35; color: white; border: none; border-radius: 4px; margin-bottom: 16px; cursor: pointer; font-size: 14px;">
                        🎨 Generate Thumbnail
                    </button>
                </div>
                
                <div>
                    <h3 style="color: #333; margin-bottom: 12px;">Bulk Actions</h3>
                    <button class="sidebar-btn" style="width: 100%; padding: 12px; background: #28a745; color: white; border: none; border-radius: 4px; margin-bottom: 8px; cursor: pointer; font-size: 14px;">
                        🚀 Bulk Optimize Channel
                    </button>
                </div>
            `;
        } else {
            content.innerHTML = `
                <div style="text-align: center; padding: 40px 0;">
                    <p style="color: #666; margin-bottom: 20px;">Navigate to a video editor to see optimization options.</p>
                    <button style="padding: 12px 24px; background: #ff6b35; color: white; border: none; border-radius: 4px; cursor: pointer;" onclick="window.location.href='/content'">
                        Go to Content
                    </button>
                </div>
            `;
        }
    }
    
    // Setup message listener for background script communication
    function setupMessageListener() {
        chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
            switch (message.action) {
                case 'toggleSidebar':
                    toggleSidebar();
                    break;
                case 'showOptimizationPanel':
                    openSidebar();
                    break;
            }
        });
    }
    
    // Send message to background script
    function sendMessageToBackground(action, data) {
        return new Promise((resolve) => {
            chrome.runtime.sendMessage({ action, data }, resolve);
        });
    }
    
    // Observe page changes
    function observePageChanges() {
        if (observerSetup) return;
        observerSetup = true;
        
        const observer = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                if (mutation.addedNodes.length > 0) {
                    // Re-add buttons if page content changes
                    setTimeout(() => {
                        addVidGeniusButton();
                        if (currentVideoData) {
                            addOptimizationButtons();
                        }
                    }, 1000);
                }
            });
        });
        
        observer.observe(document.body, {
            childList: true,
            subtree: true
        });
    }
    
    // Show notification
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 16px 20px;
            background: ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : type === 'warning' ? '#ffc107' : '#17a2b8'};
            color: white;
            border-radius: 4px;
            z-index: 10001;
            font-family: Roboto, sans-serif;
            font-size: 14px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            max-width: 300px;
        `;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 5000);
    }
    
    // Make functions globally available for sidebar buttons
    window.optimizeVideoElement = optimizeVideoElement;
    window.generateThumbnail = generateThumbnail;
    
})();