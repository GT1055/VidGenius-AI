#!/bin/bash

# VidGenius AI - Staging Deployment with Token
# Deploy directly with DigitalOcean API token

set -e

echo "🚀 VidGenius AI - Staging Deployment"
echo "====================================="

# Prompt for DigitalOcean API token
echo "📝 Please enter your DigitalOcean API token:"
echo "   (Get it from: https://cloud.digitalocean.com/account/api/tokens)"
read -s DO_TOKEN

if [ -z "$DO_TOKEN" ]; then
    echo "❌ No token provided. Exiting."
    exit 1
fi

echo ""
echo "✅ Token received, testing authentication..."

# Test authentication
if ! doctl --access-token "$DO_TOKEN" account get &> /dev/null; then
    echo "❌ Invalid token or authentication failed"
    echo "Please check your token and try again"
    exit 1
fi

echo "✅ Authentication successful!"

# Configuration
APP_NAME="vidgenius-staging"
DOMAIN="staging.vidgenius.ai"
REGION="sgp1"  # Singapore

echo ""
echo "📦 App Name: $APP_NAME"
echo "🌐 Domain: $DOMAIN"
echo "📍 Region: $REGION"

# Check for existing app
echo ""
echo "🔍 Checking for existing app..."
if doctl --access-token "$DO_TOKEN" apps list --format Name --no-header | grep -q "^${APP_NAME}$"; then
    echo "✅ Found existing app: $APP_NAME"
    APP_ID=$(doctl --access-token "$DO_TOKEN" apps list --format ID,Name --no-header | grep "$APP_NAME" | awk '{print $1}')
    echo "📋 App ID: $APP_ID"
    UPDATE_MODE=true
else
    echo "ℹ️  No existing app found, will create new one"
    UPDATE_MODE=false
fi

# Create app specification
echo ""
echo "📝 Creating app specification..."
cat > app-spec-staging.yaml << 'EOF'
name: vidgenius-staging
services:
- name: backend
  source_dir: /backend
  build_command: |
    pip install -r requirements.txt
  run_command: |
    python -m uvicorn main:app --host 0.0.0.0 --port $PORT
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  http_port: 8000
  health_check:
    http_path: /health
  envs:
  - key: ENVIRONMENT
    value: staging
  - key: DATABASE_URL
    value: ${db.DATABASE_URL}
  - key: REDIS_URL
    value: ${redis.DATABASE_URL}
  - key: SECRET_KEY
    value: staging-secret-key-change-in-production-2024
  - key: YOUTUBE_API_KEY
    value: YOUR_YOUTUBE_API_KEY
  - key: OPENAI_API_KEY
    value: demo-key
  - key: GOOGLE_CLIENT_ID
    value: YOUR_GOOGLE_CLIENT_ID
  - key: GOOGLE_CLIENT_SECRET
    value: YOUR_GOOGLE_CLIENT_SECRET
  - key: GOOGLE_REDIRECT_URI
    value: https://staging.vidgenius.ai/auth/google/callback
  - key: CORS_ORIGINS
    value: https://staging.vidgenius.ai,http://localhost:3001,http://localhost:3002
  - key: AWS_REGION
    value: ap-south-1

static_sites:
- name: frontend
  source_dir: /frontend
  build_command: |
    npm install && npm run build
  output_dir: out
  environment_slug: node-js
  envs:
  - key: NEXT_PUBLIC_API_URL
    value: ${backend.PUBLIC_URL}
  - key: NEXT_PUBLIC_ENVIRONMENT
    value: staging
  - key: NODE_ENV
    value: production

databases:
- name: db
  engine: PG
  version: "14"
  size: db-s-1vcpu-1gb
- name: redis
  engine: REDIS
  version: "7"
  size: db-s-1vcpu-1gb

domains:
- domain: staging.vidgenius.ai
  type: PRIMARY
EOF

# Deploy or update
echo ""
if [ "$UPDATE_MODE" = true ]; then
    echo "🔄 Updating existing app..."
    doctl --access-token "$DO_TOKEN" apps update $APP_ID --spec app-spec-staging.yaml --wait
    echo "✅ App updated successfully!"
else
    echo "🚀 Creating new app..."
    doctl --access-token "$DO_TOKEN" apps create --spec app-spec-staging.yaml --wait
    echo "✅ App created successfully!"

    # Get the new app ID
    APP_ID=$(doctl --access-token "$DO_TOKEN" apps list --format ID,Name --no-header | grep "$APP_NAME" | awk '{print $1}')
fi

# Wait for deployment
echo ""
echo "⏳ Waiting for deployment to complete..."
sleep 30

# Get deployment info
echo ""
echo "📊 Getting deployment information..."
APP_URL=$(doctl --access-token "$DO_TOKEN" apps get $APP_ID --format DefaultIngress --no-header)

# Cleanup
rm -f app-spec-staging.yaml

echo ""
echo "🎉 Deployment Complete!"
echo "======================"
echo "✅ App ID: $APP_ID"
echo "🔗 App URL: https://$APP_URL"
echo "🌐 Custom Domain: https://$DOMAIN"
echo ""
echo "📋 OAuth Configuration:"
echo "   Client ID: YOUR_GOOGLE_CLIENT_ID"
echo "   Redirect URI: https://staging.vidgenius.ai/auth/google/callback"
echo ""
echo "🔧 Next Steps:"
echo "1. Wait 5-10 minutes for domain propagation"
echo "2. Visit https://$DOMAIN to test the application"
echo "3. Test YouTube OAuth by clicking 'Connect YouTube Channel'"
echo "4. Check DigitalOcean dashboard for detailed logs"
echo ""
echo "📱 Your staging environment is ready for testing!"