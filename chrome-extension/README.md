# VidGenius AI Chrome Extension

The official Chrome extension for VidGenius AI - an AI-powered YouTube Creator Assistant that helps optimize titles, descriptions, thumbnails, and provides A/B testing and analytics directly within YouTube Studio.

## 🚀 Features

### Core Optimization Features
- **AI Title Optimization** - Generate SEO-friendly, click-worthy titles
- **Smart Description Writing** - Create compelling descriptions with proper keywords
- **AI Thumbnail Generation** - Generate eye-catching thumbnails using AI
- **Tag Optimization** - Suggest relevant tags to improve discoverability
- **Real-time Suggestions** - Get optimization tips as you edit videos

### Bulk Operations
- **Bulk Channel Optimization** - Optimize all videos at once
- **Batch Thumbnail Generation** - Generate thumbnails for multiple videos
- **Mass Tag Updates** - Update tags across your entire channel

### Analytics & Insights
- **Performance Tracking** - Monitor optimization impact
- **A/B Testing** - Test different titles and thumbnails
- **Engagement Analytics** - Track clicks, views, and performance metrics
- **Time-saving Stats** - See how much time VidGenius saves you

### YouTube Studio Integration
- **Seamless Integration** - Works directly within YouTube Studio
- **Sidebar Panel** - Access all features from a convenient sidebar
- **One-click Optimization** - Add optimize buttons to video editor
- **Real-time Preview** - See changes before applying them

## 📦 Installation

### From Chrome Web Store (Coming Soon)
1. Visit the [VidGenius AI Chrome Web Store page](https://chrome.google.com/webstore)
2. Click "Add to Chrome"
3. Follow the installation prompts
4. Sign in with your VidGenius account

### Development Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/vidgenius-ai/chrome-extension.git
   cd chrome-extension
   ```

2. Load the extension in Chrome:
   - Open Chrome and go to `chrome://extensions/`
   - Enable "Developer mode" in the top right
   - Click "Load unpacked"
   - Select the `chrome-extension` folder

3. The VidGenius AI extension should now appear in your Chrome toolbar

## 🔧 Setup & Configuration

### First Time Setup
1. Click the VidGenius AI icon in your Chrome toolbar
2. Sign in with your VidGenius account
3. Grant necessary permissions for YouTube Studio access
4. Navigate to [YouTube Studio](https://studio.youtube.com)
5. Look for the VidGenius AI button in the sidebar

### Account Creation
If you don't have a VidGenius account:
1. Visit [VidGenius.ai](https://vidgenius.ai/signup)
2. Create a free account
3. Choose your subscription plan
4. Return to the extension and sign in

## 📱 Usage Guide

### Quick Start
1. Open [YouTube Studio](https://studio.youtube.com)
2. Navigate to any video editor
3. Click the VidGenius AI button in the sidebar
4. Use the optimization buttons for instant improvements

### Optimizing Individual Videos
1. **Title Optimization:**
   - Click "Optimize Title" button
   - Review AI-generated suggestions
   - Apply the best option with one click

2. **Description Enhancement:**
   - Click "Optimize Description"
   - Get keyword-rich, engaging descriptions
   - Customize as needed

3. **Thumbnail Generation:**
   - Click "Generate AI Thumbnail"
   - Preview multiple options
   - Download and upload your favorite

### Bulk Operations
1. Click "Bulk Optimize Channel" for comprehensive optimization
2. Select specific video ranges or entire channel
3. Choose optimization types (titles, descriptions, thumbnails)
4. Monitor progress in the sidebar

### Analytics & Tracking
- View real-time stats in the popup
- Track optimization impact over time
- Monitor A/B test results
- Export performance reports

## ⚙️ Extension Architecture

### Files Structure
```
chrome-extension/
├── manifest.json          # Extension configuration
├── background.js          # Service worker for API calls
├── content-script.js      # YouTube Studio integration
├── popup.html            # Extension popup interface  
├── popup.js              # Popup functionality
├── sidebar.html          # Sidebar component
├── sidebar.js            # Sidebar functionality
├── styles.css            # Global styles
├── icons/                # Extension icons
│   ├── icon16.png
│   ├── icon48.png
│   └── icon128.png
└── README.md             # This file
```

### Key Components

#### Background Script (`background.js`)
- Handles authentication with VidGenius API
- Manages API requests for optimization
- Stores user settings and cache
- Provides context menu integration

#### Content Script (`content-script.js`)
- Injects VidGenius features into YouTube Studio
- Adds optimization buttons to video editor
- Handles real-time video data extraction
- Manages sidebar display and interactions

#### Popup (`popup.html` + `popup.js`)
- User authentication interface
- Quick stats and analytics dashboard
- Settings and preferences management
- Links to VidGenius web dashboard

#### Sidebar (`sidebar.html` + `sidebar.js`)
- Main optimization interface within YouTube Studio
- Video-specific optimization tools
- Bulk operation controls
- Progress tracking and notifications

### API Integration
The extension communicates with VidGenius AI servers at:
- Production: `https://vidgenius.ai/api`
- Load Balancer: `https://vidgenius-alb-1061434333.ap-south-1.elb.amazonaws.com`

### Permissions Required
- `activeTab` - Access current YouTube Studio tab
- `storage` - Store user preferences and cache
- `scripting` - Inject optimization features
- Host permissions for YouTube Studio and VidGenius API

## 🔒 Privacy & Security

### Data Handling
- Only video metadata (titles, descriptions) is sent to VidGenius servers
- No video content or personal information is accessed
- All API communications are encrypted with HTTPS
- User authentication tokens are stored securely

### Permissions Justification
- **activeTab**: Required to integrate with YouTube Studio interface
- **storage**: Needed for user settings and optimization cache
- **scripting**: Enables injection of optimization buttons and features
- **host_permissions**: YouTube Studio access and VidGenius API communication

### Privacy Policy
View our complete privacy policy at [VidGenius.ai/privacy](https://vidgenius.ai/privacy)

## 🛠️ Development

### Prerequisites
- Chrome browser with Developer Mode enabled
- Node.js (for development tools)
- VidGenius AI account with API access

### Development Setup
1. Clone the repository
2. Make your changes to the extension files
3. Reload the extension in `chrome://extensions/`
4. Test in YouTube Studio

### Building for Production
```bash
# Create production build
npm run build:extension

# Package for Chrome Web Store
npm run package:extension
```

### Testing
- Test on multiple YouTube channels
- Verify API integration works correctly
- Check responsive design on different screen sizes
- Test error handling and edge cases

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 🐛 Troubleshooting

### Common Issues

#### Extension Not Loading
- Ensure Developer Mode is enabled in Chrome
- Check that all files are present in the extension folder
- Verify manifest.json syntax is correct

#### API Connection Errors  
- Check internet connection
- Verify VidGenius account is active
- Try signing out and signing back in
- Check if YouTube Studio is fully loaded

#### Optimization Buttons Not Appearing
- Refresh YouTube Studio page
- Check if you're on a video editing page
- Ensure extension has proper permissions
- Try disabling and re-enabling the extension

#### Performance Issues
- Clear extension storage in Chrome settings
- Restart Chrome browser
- Check for conflicting extensions
- Contact support if issues persist

### Getting Help
- 📧 Email: support@vidgenius.ai
- 💬 Chat: Available on VidGenius.ai
- 📖 Documentation: [docs.vidgenius.ai](https://docs.vidgenius.ai)
- 🐛 Bug Reports: [GitHub Issues](https://github.com/vidgenius-ai/chrome-extension/issues)

## 📄 License

Copyright (c) 2024 VidGenius AI. All rights reserved.

This extension is proprietary software. Usage is subject to the VidGenius Terms of Service available at [VidGenius.ai/terms](https://vidgenius.ai/terms).

## 📞 Contact & Support

- **Website**: [VidGenius.ai](https://vidgenius.ai)
- **Support**: [support@vidgenius.ai](mailto:support@vidgenius.ai)
- **Documentation**: [docs.vidgenius.ai](https://docs.vidgenius.ai)
- **Status Page**: [status.vidgenius.ai](https://status.vidgenius.ai)

---

**Made with ❤️ by the VidGenius AI Team**

*Empowering YouTube creators with AI-driven optimization tools*