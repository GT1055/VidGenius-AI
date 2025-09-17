#!/bin/bash

# VidGenius AI - Docker Droplet Deployment
# Deploy to a DigitalOcean Droplet with Docker

set -e

echo "🚀 VidGenius AI - Docker Droplet Deployment"
echo "==========================================="

# Check for token
if [ -z "$DO_TOKEN" ]; then
    echo "❌ Please set DO_TOKEN environment variable"
    echo "Run: export DO_TOKEN=your_token_here"
    exit 1
fi

# Configuration
DROPLET_NAME="vidgenius-staging"
REGION="sgp1"
SIZE="s-2vcpu-2gb"
IMAGE="docker-20-04"

echo "🖥️  Droplet: $DROPLET_NAME"
echo "📍 Region: $REGION"
echo "💾 Size: $SIZE"

# Create droplet
echo ""
echo "🚀 Creating DigitalOcean droplet..."
doctl --access-token "$DO_TOKEN" compute droplet create $DROPLET_NAME \
    --region $REGION \
    --size $SIZE \
    --image $IMAGE \
    --ssh-keys $(doctl --access-token "$DO_TOKEN" compute ssh-key list --format ID --no-header | head -1) \
    --wait

# Get droplet IP
DROPLET_IP=$(doctl --access-token "$DO_TOKEN" compute droplet get $DROPLET_NAME --format PublicIPv4 --no-header)

echo "✅ Droplet created!"
echo "🌐 IP Address: $DROPLET_IP"

# Create docker-compose for remote deployment
cat > docker-compose.remote.yml << 'EOF'
services:
  postgres:
    image: postgres:14
    container_name: vidgenius-postgres-staging
    environment:
      POSTGRES_DB: vidgenius
      POSTGRES_USER: vidgenius
      POSTGRES_PASSWORD: VidGenius2024!
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: vidgenius-redis-staging
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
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
      - CORS_ORIGINS=https://staging.vidgenius.ai,http://localhost:3001,http://localhost:3002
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
        NEXT_PUBLIC_API_URL: http://${DROPLET_IP}:8000
        NEXT_PUBLIC_ENVIRONMENT: staging
    container_name: vidgenius-frontend-staging
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - NEXT_PUBLIC_API_URL=http://${DROPLET_IP}:8000
    depends_on:
      - backend
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    container_name: vidgenius-nginx-staging
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - frontend
      - backend
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
EOF

# Create nginx config
cat > nginx.conf << EOF
events {
    worker_connections 1024;
}

http {
    upstream backend {
        server backend:8000;
    }

    upstream frontend {
        server frontend:3000;
    }

    server {
        listen 80;
        server_name staging.vidgenius.ai $DROPLET_IP;

        location /api/ {
            proxy_pass http://backend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }

        location /auth/ {
            proxy_pass http://backend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }

        location /health {
            proxy_pass http://backend;
        }

        location / {
            proxy_pass http://frontend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }
    }
}
EOF

echo ""
echo "📦 Created Docker configuration files"
echo "🔧 Next manual steps:"
echo ""
echo "1. Copy files to droplet:"
echo "   scp -r . root@$DROPLET_IP:/opt/vidgenius/"
echo ""
echo "2. SSH to droplet and deploy:"
echo "   ssh root@$DROPLET_IP"
echo "   cd /opt/vidgenius"
echo "   docker-compose -f docker-compose.remote.yml up -d"
echo ""
echo "3. Set DNS record:"
echo "   staging.vidgenius.ai -> $DROPLET_IP"
echo ""
echo "✅ Droplet ready at: $DROPLET_IP"

# Cleanup
rm -f docker-compose.remote.yml nginx.conf