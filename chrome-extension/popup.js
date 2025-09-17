// VidGenius AI Chrome Extension - Popup Script
// Handles popup interface interactions and authentication

document.addEventListener('DOMContentLoaded', function() {
    console.log('VidGenius popup loaded');
    
    // Initialize popup
    initializePopup();
    
    // Set up event listeners
    setupEventListeners();
});

// Initialize popup based on authentication status
async function initializePopup() {
    try {
        showLoading(true);
        
        // Check authentication status
        const response = await sendMessage('getUserData');
        
        if (response.success && response.authenticated) {
            showDashboard(response.user);
            loadUserStats();
        } else {
            showLoginForm();
        }
    } catch (error) {
        console.error('Initialization error:', error);
        showError('Failed to initialize extension');
        showLoginForm();
    } finally {
        showLoading(false);
    }
}

// Set up event listeners
function setupEventListeners() {
    // Login form
    document.getElementById('login').addEventListener('submit', handleLogin);
    document.getElementById('signup-btn').addEventListener('click', handleSignup);
    document.getElementById('forgot-password').addEventListener('click', handleForgotPassword);
    
    // Dashboard actions
    document.getElementById('open-studio').addEventListener('click', openYouTubeStudio);
    document.getElementById('bulk-optimize').addEventListener('click', handleBulkOptimize);
    document.getElementById('analytics').addEventListener('click', handleAnalytics);
    document.getElementById('settings').addEventListener('click', handleSettings);
    document.getElementById('logout-btn').addEventListener('click', handleLogout);
    
    // Footer links
    document.getElementById('help-link').addEventListener('click', openHelpPage);
    document.getElementById('website-link').addEventListener('click', openWebsite);
}

// Handle login form submission
async function handleLogin(event) {
    event.preventDefault();
    
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    if (!email || !password) {
        showError('Please enter both email and password');
        return;
    }
    
    try {
        showLoading(true);
        hideMessages();
        
        const response = await sendMessage('authenticate', {
            email: email,
            password: password
        });
        
        if (response.success) {
            showSuccess('Login successful!');
            setTimeout(() => {
                showDashboard(response.user);
                loadUserStats();
            }, 1000);
        } else {
            showError(response.error || 'Login failed');
        }
    } catch (error) {
        console.error('Login error:', error);
        showError('Network error during login');
    } finally {
        showLoading(false);
    }
}

// Handle signup
function handleSignup() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai/signup'
    });
}

// Handle forgot password
function handleForgotPassword() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai/forgot-password'
    });
}

// Handle logout
async function handleLogout() {
    try {
        // Clear stored authentication data
        await chrome.storage.sync.clear();
        showLoginForm();
        showSuccess('Logged out successfully');
    } catch (error) {
        console.error('Logout error:', error);
        showError('Error during logout');
    }
}

// Open YouTube Studio
function openYouTubeStudio() {
    chrome.tabs.create({
        url: 'https://studio.youtube.com'
    });
}

// Handle bulk optimize
async function handleBulkOptimize() {
    try {
        // Check if user is on YouTube Studio
        const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
        const currentTab = tabs[0];
        
        if (currentTab.url.includes('studio.youtube.com')) {
            // Send message to content script to start bulk optimization
            chrome.tabs.sendMessage(currentTab.id, {
                action: 'startBulkOptimization'
            });
            window.close();
        } else {
            showError('Please open YouTube Studio to use bulk optimization');
            setTimeout(() => {
                chrome.tabs.create({
                    url: 'https://studio.youtube.com'
                });
            }, 2000);
        }
    } catch (error) {
        console.error('Bulk optimize error:', error);
        showError('Error starting bulk optimization');
    }
}

// Handle analytics
function handleAnalytics() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai/analytics'
    });
}

// Handle settings
function handleSettings() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai/settings'
    });
}

// Load user stats
async function loadUserStats() {
    try {
        const response = await sendMessage('getAnalytics');
        
        if (response.success) {
            const stats = response.data;
            document.getElementById('videos-optimized').textContent = stats.videosOptimized || '0';
            document.getElementById('thumbnails-generated').textContent = stats.thumbnailsGenerated || '0';
            document.getElementById('ab-tests-active').textContent = stats.abTestsActive || '0';
        } else {
            console.error('Failed to load stats:', response.error);
            // Set default values
            document.getElementById('videos-optimized').textContent = '0';
            document.getElementById('thumbnails-generated').textContent = '0';
            document.getElementById('ab-tests-active').textContent = '0';
        }
    } catch (error) {
        console.error('Stats loading error:', error);
        // Set default values
        document.getElementById('videos-optimized').textContent = '0';
        document.getElementById('thumbnails-generated').textContent = '0';
        document.getElementById('ab-tests-active').textContent = '0';
    }
}

// Show login form
function showLoginForm() {
    document.getElementById('loading').classList.remove('active');
    document.getElementById('dashboard').classList.remove('active');
    document.getElementById('login-form').classList.add('active');
    
    // Clear form
    document.getElementById('email').value = '';
    document.getElementById('password').value = '';
}

// Show dashboard
function showDashboard(user) {
    document.getElementById('loading').classList.remove('active');
    document.getElementById('login-form').classList.remove('active');
    document.getElementById('dashboard').classList.add('active');
    
    // Populate user info
    document.getElementById('user-name').textContent = user.name || user.email.split('@')[0];
    document.getElementById('user-email').textContent = user.email;
}

// Show/hide loading state
function showLoading(show) {
    if (show) {
        document.getElementById('loading').classList.add('active');
        document.getElementById('login-form').classList.remove('active');
        document.getElementById('dashboard').classList.remove('active');
    } else {
        document.getElementById('loading').classList.remove('active');
    }
}

// Show error message
function showError(message) {
    const errorElement = document.getElementById('error-message');
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.classList.add('show');
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            errorElement.classList.remove('show');
        }, 5000);
    }
}

// Show success message
function showSuccess(message) {
    const successElement = document.getElementById('success-message');
    if (successElement) {
        successElement.textContent = message;
        successElement.classList.add('show');
        
        // Auto-hide after 3 seconds
        setTimeout(() => {
            successElement.classList.remove('show');
        }, 3000);
    }
}

// Hide all messages
function hideMessages() {
    const errorElement = document.getElementById('error-message');
    const successElement = document.getElementById('success-message');
    
    if (errorElement) errorElement.classList.remove('show');
    if (successElement) successElement.classList.remove('show');
}

// Open help page
function openHelpPage() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai/help'
    });
}

// Open website
function openWebsite() {
    chrome.tabs.create({
        url: 'https://vidgenius.ai'
    });
}

// Send message to background script
function sendMessage(action, data = null) {
    return new Promise((resolve) => {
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
    });
}

// Handle keyboard shortcuts
document.addEventListener('keydown', function(event) {
    // Escape to close popup on YouTube Studio
    if (event.key === 'Escape') {
        chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
            const currentTab = tabs[0];
            if (currentTab && currentTab.url.includes('studio.youtube.com')) {
                window.close();
            }
        });
    }
    
    // Enter to submit login form
    if (event.key === 'Enter' && document.getElementById('login-form').classList.contains('active')) {
        event.preventDefault();
        document.getElementById('login').dispatchEvent(new Event('submit'));
    }
});

// Handle extension updates
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    switch (message.action) {
        case 'refreshPopup':
            initializePopup();
            break;
        case 'showError':
            showError(message.error);
            break;
        case 'showSuccess':
            showSuccess(message.message);
            break;
    }
});

// Auto-refresh stats every 30 seconds when dashboard is visible
setInterval(() => {
    if (document.getElementById('dashboard').classList.contains('active')) {
        loadUserStats();
    }
}, 30000);