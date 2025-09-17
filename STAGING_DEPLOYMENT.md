# VidGenius AI - Staging Deployment Guide

## Overview
This guide helps you deploy VidGenius AI to a staging environment on DigitalOcean with proper OAuth configuration.

## Prerequisites
- DigitalOcean account
- Docker installed
- Git repository for your code

## OAuth Configuration ✅ COMPLETED
- **Google Cloud Project**: VidGenius AI (vidgenius-ai-472317)
- **Client ID**: `[REDACTED_GOOGLE_CLIENT_ID]`
- **Client Secret**: `[REDACTED_GOOGLE_CLIENT_SECRET]`
- **Redirect URI**: `https://staging.vidgenius.ai/auth/google/callback`

## Deployment Steps

### 1. DigitalOcean Authentication
```bash
# Install doctl (already installed)
doctl auth init
# Enter your DigitalOcean API token when prompted
```

### 2. Option A: DigitalOcean App Platform (Recommended)
```bash
# Deploy using the prepared script
./deploy-digitalocean.sh staging
```

### 3. Option B: Manual Docker Deployment

#### 3.1 Create DigitalOcean Container Registry
```bash
doctl registry create vidgenius-registry
```

#### 3.2 Build and Push Docker Images
```bash
# Build backend image
docker build -t vidgenius-backend:staging ./backend

# Build frontend image
docker build -t vidgenius-frontend:staging ./frontend

# Tag for registry
docker tag vidgenius-backend:staging registry.digitalocean.com/vidgenius-registry/backend:staging
docker tag vidgenius-frontend:staging registry.digitalocean.com/vidgenius-registry/frontend:staging

# Push to registry
docker push registry.digitalocean.com/vidgenius-registry/backend:staging
docker push registry.digitalocean.com/vidgenius-registry/frontend:staging
```

#### 3.3 Create Managed Database
```bash
doctl databases create vidgenius-db-staging \
  --engine postgres \
  --version 14 \
  --size db-s-1vcpu-1gb \
  --region sgp1
```

#### 3.4 Deploy with Docker Compose
```bash
# Use the prepared docker-compose.staging.yml
docker-compose -f docker-compose.staging.yml up -d
```

### 4. Environment Variables
Set these in DigitalOcean App Platform or your deployment:

```bash
ENVIRONMENT=staging
DATABASE_URL=postgresql://vidgenius:VidGenius2024!@postgres:5432/vidgenius
REDIS_URL=redis://redis:6379
SECRET_KEY=staging-secret-key-change-in-production-2024

# YouTube API (set your actual key)
YOUTUBE_API_KEY=your_actual_youtube_api_key

# OpenAI API (set your actual key)
OPENAI_API_KEY=your_actual_openai_api_key

# OAuth Configuration (✅ READY)
GOOGLE_CLIENT_ID=[REDACTED_GOOGLE_CLIENT_ID]
GOOGLE_CLIENT_SECRET=[REDACTED_GOOGLE_CLIENT_SECRET]
GOOGLE_REDIRECT_URI=https://staging.vidgenius.ai/auth/google/callback

# CORS
CORS_ORIGINS=https://staging.vidgenius.ai,http://localhost:3001,http://localhost:3002

# Frontend
NEXT_PUBLIC_API_URL=https://staging.vidgenius.ai
NEXT_PUBLIC_ENVIRONMENT=staging
```

### 5. Domain Configuration
```bash
# Add these DNS records for staging.vidgenius.ai:
# A record: staging.vidgenius.ai -> [your_droplet_ip]
# CNAME record: www.staging.vidgenius.ai -> staging.vidgenius.ai
```

## What's Been Configured ✅

1. **OAuth Setup**: Complete Google Cloud OAuth configuration
2. **Environment Files**: Updated with new credentials
3. **Docker Configuration**: Updated docker-compose.staging.yml
4. **API URLs**: All pointing to staging.vidgenius.ai
5. **CORS**: Configured for staging domain

## Next Steps

1. **Get DigitalOcean API Token**:
   - Go to https://cloud.digitalocean.com/account/api/tokens
   - Create new token with read/write access
   - Run `doctl auth init` and enter the token

2. **Deploy**:
   ```bash
   ./deploy-digitalocean.sh staging
   ```

3. **Test OAuth**:
   - Visit https://staging.vidgenius.ai
   - Click "Connect YouTube Channel"
   - Should redirect to Google OAuth
   - After authorization, should return to your app

## Troubleshooting

### OAuth Issues
- **redirect_uri_mismatch**: Check the redirect URI exactly matches in Google Cloud Console
- **invalid_client**: Verify Client ID and Secret are correct
- **access_blocked**: Add test users in OAuth consent screen

### Domain Issues
- **DNS propagation**: Can take 24-48 hours
- **SSL certificate**: DigitalOcean provides auto-SSL for custom domains

### API Issues
- **CORS errors**: Check CORS_ORIGINS environment variable
- **Database connection**: Verify DATABASE_URL format and credentials

## Support
If you encounter issues:
1. Check DigitalOcean App Platform logs
2. Verify environment variables are set correctly
3. Test OAuth flow manually
4. Check browser console for detailed errors

---
Last updated: September 16, 2025