# YouTube Channel Connection Setup

## Overview
To enable YouTube channel connection in VidGenius AI, you need to set up Google OAuth2 credentials and YouTube Data API access.

## Prerequisites
- Google Cloud Platform account
- YouTube channel(s) you want to connect

## Step-by-Step Setup

### 1. Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Note your project ID

### 2. Enable Required APIs

Enable these APIs in your Google Cloud Console:
- YouTube Data API v3
- YouTube Analytics API
- Google OAuth2 API

**Steps:**
1. Go to **APIs & Services > Library**
2. Search for "YouTube Data API v3" and enable it
3. Search for "YouTube Analytics API" and enable it

### 3. Create OAuth2 Credentials

1. Go to **APIs & Services > Credentials**
2. Click **+ CREATE CREDENTIALS > OAuth client ID**
3. Configure OAuth consent screen if prompted:
   - Application type: Web application
   - Application name: "VidGenius AI"
   - Authorized domains: Add your domain (for production)
4. For OAuth client ID:
   - Application type: **Web application**
   - Name: "VidGenius AI OAuth Client"
   - Authorized redirect URIs:
     - `http://localhost:8000/auth/google/callback` (development)
     - `https://yourdomain.com/auth/google/callback` (production)

### 4. Get Your Credentials

After creating the OAuth client:
1. Download the JSON file or copy the credentials
2. Note your:
   - **Client ID** (looks like: `123456789012-abc123def456.apps.googleusercontent.com`)
   - **Client Secret** (looks like: `GOCSPX-ABC123DEF456GHI789`)

### 5. Configure Environment Variables

Update your `.env` file in the backend folder:

```bash
# Google OAuth2 Configuration
GOOGLE_CLIENT_ID=your_actual_client_id_here
GOOGLE_CLIENT_SECRET=your_actual_client_secret_here
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback

# YouTube Data API Key (optional, for public data)
YOUTUBE_API_KEY=your_youtube_api_key_here
```

### 6. Update OAuth Consent Screen (Important!)

1. Go to **APIs & Services > OAuth consent screen**
2. Add these scopes:
   - `https://www.googleapis.com/auth/youtube.readonly`
   - `https://www.googleapis.com/auth/youtube.force-ssl`
   - `https://www.googleapis.com/auth/youtubepartner`
   - `https://www.googleapis.com/auth/yt-analytics.readonly`
3. Add test users (for development):
   - Add the Gmail accounts that will test the connection
4. For production: Submit for verification (this can take weeks)

### 7. Test the Connection

1. Restart your backend server
2. Go to VidGenius AI dashboard
3. Click "Connect YouTube Channel"
4. You should be redirected to Google OAuth
5. Grant permissions for YouTube access
6. You'll be redirected back with your channel connected

## Common Issues

### "Error 404 (Not Found)" on Google OAuth
- **Cause**: Invalid client ID, unauthorized redirect URI, or API not enabled
- **Fix**: Double-check all credentials and redirect URIs match exactly

### "Access blocked: This app's request is invalid"
- **Cause**: OAuth consent screen not configured properly
- **Fix**: Configure OAuth consent screen and add required scopes

### "The OAuth client was not found"
- **Cause**: Client ID is incorrect or project is wrong
- **Fix**: Verify client ID matches exactly (case-sensitive)

### "redirect_uri_mismatch"
- **Cause**: Redirect URI doesn't match what's configured in Google Cloud
- **Fix**: Ensure redirect URI matches exactly: `http://localhost:8000/auth/google/callback`

## Production Deployment

For production:
1. Update redirect URI to your production domain
2. Configure OAuth consent screen for external users
3. Submit app for verification (required for >100 users)
4. Use HTTPS for all redirect URIs
5. Update CORS origins in backend configuration

## Security Notes

- Never commit OAuth credentials to version control
- Use environment variables for all sensitive data
- Regularly rotate client secrets
- Monitor API usage in Google Cloud Console
- Set appropriate rate limits and quotas

## Testing Without Full Setup

If you don't have OAuth credentials yet, the app will:
1. Show a message about OAuth not being configured
2. Provide setup instructions
3. Allow you to continue with demo mode for development

## Support

For issues with this setup:
1. Check Google Cloud Console error messages
2. Verify all APIs are enabled
3. Confirm redirect URIs match exactly
4. Check browser network tab for detailed error messages

---
Last updated: September 2024