#!/bin/bash

# Upload VidGenius AI to DigitalOcean droplet and deploy

set -e

DROPLET_IP="139.59.241.210"
REMOTE_PATH="/opt/vidgenius"

echo "🚀 Uploading VidGenius AI to Droplet"
echo "===================================="
echo "📍 Target: root@$DROPLET_IP:$REMOTE_PATH"

# Create upload package excluding unnecessary files
echo "📦 Preparing files for upload..."
rsync -av --progress \
    --exclude='.git' \
    --exclude='node_modules' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.env.local' \
    --exclude='venv' \
    --exclude='.next' \
    --exclude='out' \
    . root@$DROPLET_IP:$REMOTE_PATH/

echo "✅ Files uploaded successfully!"

# Create deployment script for remote server
cat << 'EOF' > deploy-on-server.sh
#!/bin/bash
set -e

echo "🐳 Starting VidGenius AI deployment..."

# Update system
apt-get update
apt-get install -y docker-compose

# Navigate to project directory
cd /opt/vidgenius

# Create Docker configuration
cat > docker-compose.production.yml << 'COMPOSE_EOF'
version: '3.8'

services:
  postgres:
    image: postgres:14
    container_name: vidgenius-postgres
    environment:
      POSTGRES_DB: vidgenius
      POSTGRES_USER: vidgenius
      POSTGRES_PASSWORD: VidGenius2024!
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backend/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: vidgenius-redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile.prod
    container_name: vidgenius-backend
    environment:
      - ENVIRONMENT=staging
      - DATABASE_URL=postgresql://vidgenius:VidGenius2024!@postgres:5432/vidgenius
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=staging-secret-key-change-in-production-2024
      - YOUTUBE_API_KEY=YOUR_YOUTUBE_API_KEY
      - OPENAI_API_KEY=demo-key
      - GOOGLE_CLIENT_ID=YOUR_GOOGLE_CLIENT_ID
      - GOOGLE_CLIENT_SECRET=[REDACTED_GOOGLE_CLIENT_SECRET]
      - GOOGLE_REDIRECT_URI=https://staging.vidgenius.ai/auth/google/callback
      - CORS_ORIGINS=https://staging.vidgenius.ai,http://167.99.77.46,http://167.99.77.46:3000
      - AWS_REGION=ap-south-1
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
      args:
        NEXT_PUBLIC_API_URL: http://167.99.77.46:8000
        NEXT_PUBLIC_ENVIRONMENT: staging
    container_name: vidgenius-frontend
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - NEXT_PUBLIC_API_URL=http://167.99.77.46:8000
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
COMPOSE_EOF

# Build and start services
echo "🏗️  Building Docker containers..."
docker-compose -f docker-compose.production.yml build

echo "🚀 Starting services..."
docker-compose -f docker-compose.production.yml up -d

echo "⏳ Waiting for services to start..."
sleep 30

echo "🔍 Checking service status..."
docker-compose -f docker-compose.production.yml ps

echo ""
echo "🎉 Deployment Complete!"
echo "======================"
echo "✅ Backend: http://167.99.77.46:8000"
echo "✅ Frontend: http://167.99.77.46:3000"
echo "✅ Health Check: http://167.99.77.46:8000/health"
echo ""
echo "📋 OAuth Configuration:"
echo "   Redirect URI: https://staging.vidgenius.ai/auth/google/callback"
echo ""
echo "🔧 Next Steps:"
echo "1. Set DNS record: staging.vidgenius.ai -> 167.99.77.46"
echo "2. Test the application at http://167.99.77.46:3000"
echo "3. Test OAuth functionality"

EOF

# Upload and execute deployment script
echo "📤 Uploading deployment script..."
scp deploy-on-server.sh root@$DROPLET_IP:$REMOTE_PATH/

echo "🚀 Executing deployment on server..."
ssh root@$DROPLET_IP "cd $REMOTE_PATH && chmod +x deploy-on-server.sh && ./deploy-on-server.sh"

echo ""
echo "🎉 VidGenius AI Deployed Successfully!"
echo "====================================="
echo "🌐 Staging URL: http://167.99.77.46:3000"
echo "🔗 API URL: http://167.99.77.46:8000"
echo ""
echo "📋 Next Steps:"
echo "1. Set DNS record: staging.vidgenius.ai -> 167.99.77.46"
echo "2. Test at: http://167.99.77.46:3000"
echo "3. Test YouTube OAuth functionality"

# Cleanup
rm deploy-on-server.sh