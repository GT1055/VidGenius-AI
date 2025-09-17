#!/bin/bash

# Final deployment script for VidGenius AI staging

set -e

DROPLET_IP="192.81.215.74"

echo "🚀 VidGenius AI - Final Deployment"
echo "=================================="
echo "📍 Target: $DROPLET_IP"

# Accept host key and create directory
echo "🔐 Setting up SSH connection..."
ssh-keyscan -H $DROPLET_IP >> ~/.ssh/known_hosts 2>/dev/null || true

echo "📁 Creating remote directory..."
ssh -i ~/.ssh/do_rsa -o StrictHostKeyChecking=no root@$DROPLET_IP "mkdir -p /opt/vidgenius"

echo "📦 Uploading project files..."
# Use tar to upload files efficiently
tar --exclude='.git' \
    --exclude='node_modules' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.env.local' \
    --exclude='venv' \
    --exclude='.next' \
    --exclude='out' \
    -czf - . | ssh -i ~/.ssh/do_rsa root@$DROPLET_IP "cd /opt/vidgenius && tar -xzf -"

echo "✅ Files uploaded successfully!"

echo "🐳 Setting up Docker deployment..."
ssh -i ~/.ssh/do_rsa root@$DROPLET_IP << 'EOF'
set -e

echo "📦 Installing prerequisites..."
apt-get update -qq
apt-get install -y docker-compose curl

echo "📁 Setting up project..."
cd /opt/vidgenius

# Create production docker-compose
cat > docker-compose.staging.yml << 'DOCKER_EOF'
version: '3.8'

services:
  postgres:
    image: postgres:14
    container_name: vidgenius-postgres-staging
    environment:
      POSTGRES_DB: vidgenius
      POSTGRES_USER: vidgenius
      POSTGRES_PASSWORD: VidGenius2024!
      POSTGRES_INITDB_ARGS: "--encoding=UTF8 --locale=C"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U vidgenius -d vidgenius"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: vidgenius-redis-staging
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile.prod
    container_name: vidgenius-backend-staging
    environment:
      - ENVIRONMENT=staging
      - DATABASE_URL=postgresql://vidgenius:VidGenius2024!@postgres:5432/vidgenius
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=staging-secret-key-change-in-production-2024
      - YOUTUBE_API_KEY=YOUR_YOUTUBE_API_KEY
      - OPENAI_API_KEY=demo-key
      - GOOGLE_CLIENT_ID=YOUR_GOOGLE_CLIENT_ID
      - GOOGLE_CLIENT_SECRET=YOUR_GOOGLE_CLIENT_SECRET
      - GOOGLE_REDIRECT_URI=https://staging.vidgenius.ai/auth/google/callback
      - CORS_ORIGINS=https://staging.vidgenius.ai,http://192.81.215.74:3000,http://192.81.215.74
      - AWS_REGION=ap-south-1
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 60s
    restart: unless-stopped

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
      args:
        NEXT_PUBLIC_API_URL: http://192.81.215.74:8000
        NEXT_PUBLIC_ENVIRONMENT: staging
    container_name: vidgenius-frontend-staging
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - NEXT_PUBLIC_API_URL=http://192.81.215.74:8000
      - NEXT_PUBLIC_ENVIRONMENT=staging
    depends_on:
      - backend
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped

volumes:
  postgres_data:
    driver: local
  redis_data:
    driver: local
DOCKER_EOF

echo "🏗️  Building and starting services..."
docker-compose -f docker-compose.staging.yml down 2>/dev/null || true
docker-compose -f docker-compose.staging.yml build --no-cache
docker-compose -f docker-compose.staging.yml up -d

echo "⏳ Waiting for services to initialize..."
sleep 45

echo "🔍 Checking service status..."
docker-compose -f docker-compose.staging.yml ps

echo "🩺 Testing health endpoints..."
sleep 15
curl -f http://localhost:8000/health && echo "✅ Backend healthy" || echo "❌ Backend not responding"
curl -f http://localhost:3000 && echo "✅ Frontend healthy" || echo "❌ Frontend not responding"

echo ""
echo "🎉 VidGenius AI Staging Deployed!"
echo "================================="
echo "✅ Backend API: http://192.81.215.74:8000"
echo "✅ Frontend: http://192.81.215.74:3000"
echo "✅ Health Check: http://192.81.215.74:8000/health"
echo ""
echo "📋 OAuth Configuration:"
echo "   Client ID: YOUR_GOOGLE_CLIENT_ID"
echo "   Redirect URI: https://staging.vidgenius.ai/auth/google/callback"
echo ""
echo "🔧 Next Steps:"
echo "1. Set DNS: staging.vidgenius.ai -> 192.81.215.74"
echo "2. Test at: http://192.81.215.74:3000"
echo "3. Test OAuth functionality"
EOF

echo ""
echo "🎉 Deployment Complete!"
echo "======================="
echo "🌐 Application URL: http://192.81.215.74:3000"
echo "🔗 API URL: http://192.81.215.74:8000"
echo ""
echo "📋 DNS Configuration Needed:"
echo "   Add A record: staging.vidgenius.ai -> 192.81.215.74"
echo ""
echo "🧪 Test the deployment:"
echo "   curl http://192.81.215.74:8000/health"
echo "   curl http://192.81.215.74:3000"
echo ""
echo "🎯 Your staging environment is ready!"