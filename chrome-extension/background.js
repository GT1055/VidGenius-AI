// VidGenius AI Chrome Extension - Background Service Worker
// Handles authentication, storage, and API communication

const VIDGENIUS_API_BASE = 'https://vidgenius-alb-1061434333.ap-south-1.elb.amazonaws.com';
const VIDGENIUS_DOMAIN = 'https://vidgenius.ai';

// Extension installation and update handlers
chrome.runtime.onInstalled.addListener((details) => {
  console.log('VidGenius AI Extension installed:', details.reason);
  
  if (details.reason === 'install') {
    // Open welcome page on first install
    chrome.tabs.create({
      url: chrome.runtime.getURL('welcome.html')
    });
  }
  
  // Initialize default settings
  chrome.storage.sync.set({
    autoOptimize: false,
    apiEndpoint: VIDGENIUS_API_BASE,
    lastSync: Date.now()
  });
});

// Handle messages from content scripts and popup
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  console.log('Background received message:', message);
  
  switch (message.action) {
    case 'authenticate':
      handleAuthentication(message.data, sendResponse);
      return true; // Keep message channel open for async response
      
    case 'optimizeVideo':
      handleVideoOptimization(message.data, sendResponse);
      return true;
      
    case 'bulkOptimize':
      handleBulkOptimization(message.data, sendResponse);
      return true;
      
    case 'getAnalytics':
      handleAnalyticsRequest(message.data, sendResponse);
      return true;
      
    case 'getUserData':
      getUserData(sendResponse);
      return true;
      
    case 'saveSettings':
      saveSettings(message.data, sendResponse);
      return true;
      
    default:
      sendResponse({ error: 'Unknown action' });
  }
});

// Authentication handler
async function handleAuthentication(data, sendResponse) {
  try {
    const response = await fetch(`${VIDGENIUS_API_BASE}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data)
    });
    
    const result = await response.json();
    
    if (response.ok) {
      // Store authentication token
      await chrome.storage.sync.set({
        authToken: result.access_token,
        userData: result.user,
        loginTime: Date.now()
      });
      
      sendResponse({ success: true, user: result.user });
    } else {
      sendResponse({ error: result.message || 'Authentication failed' });
    }
  } catch (error) {
    console.error('Authentication error:', error);
    sendResponse({ error: 'Network error during authentication' });
  }
}

// Video optimization handler
async function handleVideoOptimization(data, sendResponse) {
  try {
    const authData = await chrome.storage.sync.get(['authToken']);
    
    if (!authData.authToken) {
      sendResponse({ error: 'User not authenticated' });
      return;
    }
    
    const response = await fetch(`${VIDGENIUS_API_BASE}/api/optimize/video`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authData.authToken}`
      },
      body: JSON.stringify(data)
    });
    
    const result = await response.json();
    
    if (response.ok) {
      sendResponse({ success: true, data: result });
    } else {
      sendResponse({ error: result.message || 'Optimization failed' });
    }
  } catch (error) {
    console.error('Optimization error:', error);
    sendResponse({ error: 'Network error during optimization' });
  }
}

// Bulk optimization handler
async function handleBulkOptimization(data, sendResponse) {
  try {
    const authData = await chrome.storage.sync.get(['authToken']);
    
    if (!authData.authToken) {
      sendResponse({ error: 'User not authenticated' });
      return;
    }
    
    const response = await fetch(`${VIDGENIUS_API_BASE}/api/optimize/bulk`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authData.authToken}`
      },
      body: JSON.stringify(data)
    });
    
    const result = await response.json();
    
    if (response.ok) {
      sendResponse({ success: true, data: result });
    } else {
      sendResponse({ error: result.message || 'Bulk optimization failed' });
    }
  } catch (error) {
    console.error('Bulk optimization error:', error);
    sendResponse({ error: 'Network error during bulk optimization' });
  }
}

// Analytics request handler
async function handleAnalyticsRequest(data, sendResponse) {
  try {
    const authData = await chrome.storage.sync.get(['authToken']);
    
    if (!authData.authToken) {
      sendResponse({ error: 'User not authenticated' });
      return;
    }
    
    const response = await fetch(`${VIDGENIUS_API_BASE}/api/analytics`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${authData.authToken}`
      }
    });
    
    const result = await response.json();
    
    if (response.ok) {
      sendResponse({ success: true, data: result });
    } else {
      sendResponse({ error: result.message || 'Analytics request failed' });
    }
  } catch (error) {
    console.error('Analytics error:', error);
    sendResponse({ error: 'Network error during analytics request' });
  }
}

// Get user data from storage
async function getUserData(sendResponse) {
  try {
    const data = await chrome.storage.sync.get(['authToken', 'userData', 'loginTime']);
    
    if (data.authToken && data.userData) {
      // Check if token is still valid (24 hours)
      const tokenAge = Date.now() - (data.loginTime || 0);
      if (tokenAge < 24 * 60 * 60 * 1000) {
        sendResponse({ success: true, user: data.userData, authenticated: true });
      } else {
        // Token expired, clear storage
        await chrome.storage.sync.remove(['authToken', 'userData', 'loginTime']);
        sendResponse({ success: true, authenticated: false });
      }
    } else {
      sendResponse({ success: true, authenticated: false });
    }
  } catch (error) {
    console.error('Get user data error:', error);
    sendResponse({ error: 'Failed to get user data' });
  }
}

// Save settings
async function saveSettings(data, sendResponse) {
  try {
    await chrome.storage.sync.set(data);
    sendResponse({ success: true });
  } catch (error) {
    console.error('Save settings error:', error);
    sendResponse({ error: 'Failed to save settings' });
  }
}

// Context menu setup for YouTube Studio
chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: 'vidgenius-optimize',
    title: 'Optimize with VidGenius AI',
    contexts: ['page'],
    documentUrlPatterns: ['https://studio.youtube.com/*']
  });
});

// Context menu click handler
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === 'vidgenius-optimize') {
    chrome.tabs.sendMessage(tab.id, {
      action: 'showOptimizationPanel'
    });
  }
});

// Handle extension icon click
chrome.action.onClicked.addListener((tab) => {
  if (tab.url.includes('studio.youtube.com')) {
    // If on YouTube Studio, inject sidebar
    chrome.tabs.sendMessage(tab.id, {
      action: 'toggleSidebar'
    });
  } else {
    // Otherwise open popup
    chrome.action.openPopup();
  }
});

// Periodic sync with VidGenius backend
setInterval(async () => {
  try {
    const data = await chrome.storage.sync.get(['authToken', 'lastSync']);
    
    if (data.authToken) {
      const response = await fetch(`${VIDGENIUS_API_BASE}/api/sync`, {
        headers: {
          'Authorization': `Bearer ${data.authToken}`
        }
      });
      
      if (response.ok) {
        await chrome.storage.sync.set({ lastSync: Date.now() });
      }
    }
  } catch (error) {
    console.error('Sync error:', error);
  }
}, 30 * 60 * 1000); // Sync every 30 minutes