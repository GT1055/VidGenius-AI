#!/bin/bash

# VidGenius AI - DigitalOcean Deployment Script
# Supports staging and production environments

set -e

# Parse environment argument
ENVIRONMENT=${1:-staging}
if [ "$ENVIRONMENT" != "staging" ] && [ "$ENVIRONMENT" != "production" ]; then
    echo "Usage: $0 [staging|production]"
    echo "Example: $0 staging"
    exit 1
fi

# Configuration based on environment
if [ "$ENVIRONMENT" = "production" ]; then
    APP_NAME="vidgenius-prod"
    DOMAIN="vidgenius.ai"
    DB_NAME="vidgenius-db-prod"
else
    APP_NAME="vidgenius-staging"
    DOMAIN="staging.vidgenius.ai"
    DB_NAME="vidgenius-db-staging"
fi

# Generate unique tag
NEW_TAG="v$(date +%s)"
echo "🏷️  Using tag: $NEW_TAG for $ENVIRONMENT"

echo "🚀 Deploying VidGenius AI to DigitalOcean $ENVIRONMENT"

# Check if doctl is installed
if ! command -v doctl &> /dev/null; then
    echo "❌ doctl (DigitalOcean CLI) is not installed."
    echo "Installing doctl..."

    # Install doctl for macOS
    cd /usr/local/bin
    curl -sL https://github.com/digitalocean/doctl/releases/download/v1.104.0/doctl-1.104.0-darwin-amd64.tar.gz | tar -xzv
    sudo mv doctl /usr/local/bin

    echo "✅ doctl installed. Please run 'doctl auth init' to authenticate."
    echo "Then run this script again."
    exit 1
fi

# 1. Create DigitalOcean App Platform spec
echo "📦 Creating app specification..."
cat > app-spec-${ENVIRONMENT}.yaml << EOF
name: ${APP_NAME}
services:
- name: backend
  source_dir: /backend
  github:
    repo: your-github-repo/vidgenius-ai
    branch: main
  run_command: python -m uvicorn main:app --host 0.0.0.0 --port \$PORT
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  http_port: 8000
  health_check:
    http_path: /health
  envs:
  - key: ENVIRONMENT
    value: ${ENVIRONMENT}
  - key: DATABASE_URL
    value: \${db.DATABASE_URL}
  - key: SECRET_KEY
    value: your-secret-key-here
  - key: YOUTUBE_API_KEY
    value: your-youtube-api-key
  - key: OPENAI_API_KEY
    value: your-openai-api-key

databases:
- name: db
  engine: PG
  version: "14"
  size: basic-xxs

static_sites:
- name: frontend
  source_dir: /frontend
  github:
    repo: your-github-repo/vidgenius-ai
    branch: main
  build_command: npm install && npm run build
  output_dir: out
  environment_slug: node-js
  envs:
  - key: NEXT_PUBLIC_API_URL
    value: \${backend.PUBLIC_URL}
  - key: NODE_ENV
    value: production

domains:
- domain: ${DOMAIN}
  type: PRIMARY
EOF

echo "🚀 Deploying with DigitalOcean App Platform..."

# Create or update the app
if doctl apps list --format Name | grep -q ${APP_NAME}; then
    # Update existing app
    APP_ID=$(doctl apps list --format ID,Name --no-header | grep ${APP_NAME} | cut -d' ' -f1)
    doctl apps update $APP_ID --spec app-spec-${ENVIRONMENT}.yaml --wait
    echo "✅ App updated: $APP_ID"
else
    # Create new app
    doctl apps create --spec app-spec-${ENVIRONMENT}.yaml --wait
    APP_ID=$(doctl apps list --format ID,Name --no-header | grep ${APP_NAME} | cut -d' ' -f1)
    echo "✅ App created: $APP_ID"
fi

# Wait for deployment to complete
echo "⏳ Waiting for deployment to complete..."
sleep 30

# Get app info
APP_URL=$(doctl apps get $APP_ID --format DefaultIngress --no-header)

echo "📝 Deployment Summary for $ENVIRONMENT:"
echo "✅ App ID: $APP_ID"
echo "✅ Backend API: https://${APP_URL}"
echo "✅ Frontend: https://${APP_URL}"
echo "✅ Domain: https://${DOMAIN}"

# Cleanup
rm -f app-spec-${ENVIRONMENT}.yaml

echo "🎉 VidGenius AI deployed successfully to DigitalOcean $ENVIRONMENT!"
echo "📱 Your app is now live at: https://${APP_URL}"

if [ "$ENVIRONMENT" = "production" ]; then
    echo "🔗 Next steps:"
    echo "   1. Verify your domain DNS settings"
    echo "   2. Check SSL certificate status"
    echo "   3. Set up monitoring and alerts"
    echo "   4. Configure environment variables in DigitalOcean dashboard"
fi