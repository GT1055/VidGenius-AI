#!/bin/bash

# VidGenius AI - Production Deployment Script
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
REGION="ap-south-1"  # Mumbai - closest to Indian users
APP_NAME="vidgenius-ai"

if [ "$ENVIRONMENT" = "production" ]; then
    CLUSTER_NAME="vidgenius-cluster-prod"
    SERVICE_NAME="vidgenius-backend-prod"
    ECR_REPO="vidgenius-ai-prod"
    DOMAIN="vidgenius.ai"
    DB_INSTANCE="vidgenius-db-prod"
    FRONTEND_BUCKET="vidgenius-frontend-prod"
else
    CLUSTER_NAME="vidgenius-cluster-staging"
    SERVICE_NAME="vidgenius-backend-staging"
    ECR_REPO="vidgenius-ai-staging"
    DOMAIN="staging.vidgenius.ai"
    DB_INSTANCE="vidgenius-db-staging"
    FRONTEND_BUCKET="vidgenius-frontend-staging"
fi

# Generate unique tag
NEW_TAG="v$(date +%s)"
echo "🏷️  Using tag: $NEW_TAG for $ENVIRONMENT"

echo "🚀 Deploying VidGenius AI to $ENVIRONMENT (Mumbai Region)"

# 1. Create ECR Repository if not exists
echo "📦 Setting up ECR repository..."
aws ecr create-repository \
    --repository-name $ECR_REPO \
    --region $REGION \
    --image-scanning-configuration scanOnPush=true || echo "Repository already exists"

# Get ECR login
ECR_URI=$(aws ecr describe-repositories --repository-names $ECR_REPO --region $REGION --query 'repositories[0].repositoryUri' --output text)
aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $ECR_URI

# 2. Build and Push Backend Docker Image
echo "🏗️  Building backend Docker image..."
cd backend

# Create production Dockerfile if it doesn't exist
if [ ! -f "Dockerfile.prod" ]; then
    cat > Dockerfile.prod << 'EOF'
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd --create-home --shell /bin/bash appuser
RUN chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')" || exit 1

# Start application
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF
fi

docker build -f Dockerfile.prod -t $ECR_REPO:$NEW_TAG .
docker tag $ECR_REPO:$NEW_TAG $ECR_URI:$NEW_TAG
docker tag $ECR_REPO:$NEW_TAG $ECR_URI:latest
docker push $ECR_URI:$NEW_TAG
docker push $ECR_URI:latest
cd ..

echo "✅ Backend image pushed: $ECR_URI:$NEW_TAG"

# 3. Create/Update ECS Cluster
echo "⚙️  Setting up ECS cluster..."
aws ecs create-cluster \
    --cluster-name $CLUSTER_NAME \
    --capacity-providers FARGATE \
    --default-capacity-provider-strategy capacityProvider=FARGATE,weight=1 \
    --region $REGION || echo "Cluster already exists"

# 4. Create RDS Database if not exists
echo "🗄️  Setting up PostgreSQL database..."
DB_EXISTS=$(aws rds describe-db-instances --db-instance-identifier $DB_INSTANCE --region $REGION 2>/dev/null || echo "not_found")

if [ "$DB_EXISTS" = "not_found" ]; then
    # Create DB subnet group
    aws rds create-db-subnet-group \
        --db-subnet-group-name ${DB_INSTANCE}-subnet-group \
        --db-subnet-group-description "Subnet group for $DB_INSTANCE" \
        --subnet-ids $(aws ec2 describe-subnets --region $REGION --query 'Subnets[?DefaultForAz==`true`].SubnetId' --output text | tr '\t' ' ') \
        --region $REGION || echo "Subnet group already exists"

    # Create database
    aws rds create-db-instance \
        --db-instance-identifier $DB_INSTANCE \
        --db-instance-class db.t3.micro \
        --engine postgres \
        --master-username vidgenius \
        --master-user-password VidGenius2024! \
        --allocated-storage 20 \
        --vpc-security-group-ids $(aws ec2 describe-security-groups --region $REGION --query 'SecurityGroups[?GroupName==`default`].GroupId' --output text) \
        --db-subnet-group-name ${DB_INSTANCE}-subnet-group \
        --backup-retention-period 7 \
        --storage-encrypted \
        --region $REGION

    echo "⏳ Waiting for database to be available..."
    aws rds wait db-instance-available --db-instance-identifier $DB_INSTANCE --region $REGION
fi

# Get database endpoint
DB_ENDPOINT=$(aws rds describe-db-instances --db-instance-identifier $DB_INSTANCE --region $REGION --query 'DBInstances[0].Endpoint.Address' --output text)

# 5. Update secrets in AWS Secrets Manager
echo "🔐 Updating secrets..."
aws secretsmanager update-secret \
    --secret-id "vidgenius/database-url" \
    --secret-string "postgresql://vidgenius:VidGenius2024!@$DB_ENDPOINT:5432/vidgenius" \
    --region $REGION || \
aws secretsmanager create-secret \
    --name "vidgenius/database-url" \
    --secret-string "postgresql://vidgenius:VidGenius2024!@$DB_ENDPOINT:5432/vidgenius" \
    --region $REGION

# 6. Create/Update ECS Task Definition
echo "📋 Creating task definition..."
cat > task-definition-${ENVIRONMENT}.json << EOF
{
  "family": "vidgenius-ai-backend-${ENVIRONMENT}",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::746669201078:role/ecsTaskExecutionRole",
  "taskRoleArn": "arn:aws:iam::746669201078:role/vidgenius-task-role",
  "containerDefinitions": [
    {
      "name": "vidgenius-backend",
      "image": "$ECR_URI:$NEW_TAG",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "essential": true,
      "environment": [
        {
          "name": "ENVIRONMENT",
          "value": "$ENVIRONMENT"
        },
        {
          "name": "AWS_REGION",
          "value": "$REGION"
        }
      ],
      "secrets": [
        {
          "name": "DATABASE_URL",
          "valueFrom": "arn:aws:secretsmanager:$REGION:746669201078:secret:vidgenius/database-url-qVQOkH"
        },
        {
          "name": "SECRET_KEY",
          "valueFrom": "arn:aws:secretsmanager:$REGION:746669201078:secret:vidgenius/secret-key-CrbBPL"
        },
        {
          "name": "YOUTUBE_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:$REGION:746669201078:secret:vidgenius/youtube-api-key-B6tn4z"
        },
        {
          "name": "OPENAI_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:$REGION:746669201078:secret:vidgenius/openai-api-key-rqjh5w"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/vidgenius-ai-${ENVIRONMENT}",
          "awslogs-region": "$REGION",
          "awslogs-stream-prefix": "ecs"
        }
      },
      "healthCheck": {
        "command": [
          "CMD-SHELL",
          "curl -f http://localhost:8000/health || exit 1"
        ],
        "interval": 30,
        "timeout": 5,
        "retries": 3,
        "startPeriod": 60
      }
    }
  ]
}
EOF

aws ecs register-task-definition \
    --cli-input-json file://task-definition-${ENVIRONMENT}.json \
    --region $REGION

# 7. Create CloudWatch Log Group
aws logs create-log-group \
    --log-group-name "/ecs/vidgenius-ai-${ENVIRONMENT}" \
    --region $REGION || echo "Log group already exists"

# 8. Create/Update ECS Service with Load Balancer
echo "🌐 Setting up load balancer and service..."

# Create Application Load Balancer if not exists
ALB_EXISTS=$(aws elbv2 describe-load-balancers --names "vidgenius-alb-${ENVIRONMENT}" --region $REGION 2>/dev/null || echo "not_found")

if [ "$ALB_EXISTS" = "not_found" ]; then
    # Get default VPC and subnets
    DEFAULT_VPC=$(aws ec2 describe-vpcs --filters "Name=is-default,Values=true" --region $REGION --query 'Vpcs[0].VpcId' --output text)
    SUBNETS=$(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$DEFAULT_VPC" --region $REGION --query 'Subnets[].SubnetId' --output text | tr '\t' ' ')

    # Create security group for ALB
    ALB_SG=$(aws ec2 create-security-group \
        --group-name "vidgenius-alb-sg-${ENVIRONMENT}" \
        --description "Security group for VidGenius ALB ${ENVIRONMENT}" \
        --vpc-id $DEFAULT_VPC \
        --region $REGION \
        --query 'GroupId' --output text)

    # Allow HTTP and HTTPS traffic
    aws ec2 authorize-security-group-ingress \
        --group-id $ALB_SG \
        --protocol tcp \
        --port 80 \
        --cidr 0.0.0.0/0 \
        --region $REGION

    aws ec2 authorize-security-group-ingress \
        --group-id $ALB_SG \
        --protocol tcp \
        --port 443 \
        --cidr 0.0.0.0/0 \
        --region $REGION

    # Create ALB
    ALB_ARN=$(aws elbv2 create-load-balancer \
        --name "vidgenius-alb-${ENVIRONMENT}" \
        --subnets $SUBNETS \
        --security-groups $ALB_SG \
        --region $REGION \
        --query 'LoadBalancers[0].LoadBalancerArn' --output text)

    # Create target group
    TG_ARN=$(aws elbv2 create-target-group \
        --name "vidgenius-tg-${ENVIRONMENT}" \
        --protocol HTTP \
        --port 8000 \
        --vpc-id $DEFAULT_VPC \
        --target-type ip \
        --health-check-path "/health" \
        --health-check-interval-seconds 30 \
        --healthy-threshold-count 2 \
        --unhealthy-threshold-count 3 \
        --region $REGION \
        --query 'TargetGroups[0].TargetGroupArn' --output text)

    # Create listener
    aws elbv2 create-listener \
        --load-balancer-arn $ALB_ARN \
        --protocol HTTP \
        --port 80 \
        --default-actions Type=forward,TargetGroupArn=$TG_ARN \
        --region $REGION
else
    # Get existing target group
    TG_ARN=$(aws elbv2 describe-target-groups --names "vidgenius-tg-${ENVIRONMENT}" --region $REGION --query 'TargetGroups[0].TargetGroupArn' --output text)
fi

# 9. Create ECS Service
echo "🎯 Creating ECS service..."

# Get subnets and security group for service
DEFAULT_VPC=$(aws ec2 describe-vpcs --filters "Name=is-default,Values=true" --region $REGION --query 'Vpcs[0].VpcId' --output text)
SUBNETS=$(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$DEFAULT_VPC" --region $REGION --query 'Subnets[].SubnetId' --output text | tr '\t' ' ')
DEFAULT_SG=$(aws ec2 describe-security-groups --filters "Name=vpc-id,Values=$DEFAULT_VPC" "Name=group-name,Values=default" --region $REGION --query 'SecurityGroups[0].GroupId' --output text)

# Create service
aws ecs create-service \
    --cluster $CLUSTER_NAME \
    --service-name $SERVICE_NAME \
    --task-definition "vidgenius-ai-backend-${ENVIRONMENT}" \
    --desired-count 2 \
    --launch-type FARGATE \
    --network-configuration "awsvpcConfiguration={subnets=[$SUBNETS],securityGroups=[$DEFAULT_SG],assignPublicIp=ENABLED}" \
    --load-balancers "targetGroupArn=$TG_ARN,containerName=vidgenius-backend,containerPort=8000" \
    --region $REGION || \
aws ecs update-service \
    --cluster $CLUSTER_NAME \
    --service $SERVICE_NAME \
    --task-definition "vidgenius-ai-backend-${ENVIRONMENT}" \
    --desired-count 2 \
    --region $REGION

# 10. Deploy Frontend to S3 + CloudFront
echo "🌍 Deploying frontend..."
cd frontend

# Install dependencies and build
npm install
npm run build

# Create S3 bucket for frontend
aws s3 mb s3://$FRONTEND_BUCKET --region $REGION || echo "Bucket already exists"

# Enable static website hosting
aws s3 website s3://$FRONTEND_BUCKET --index-document index.html --error-document index.html

# Upload build files
aws s3 sync .next/static s3://$FRONTEND_BUCKET/_next/static --delete
aws s3 sync out s3://$FRONTEND_BUCKET --delete || aws s3 sync .next s3://$FRONTEND_BUCKET --delete

# Make bucket public for website hosting
aws s3api put-bucket-policy --bucket $FRONTEND_BUCKET --policy '{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::'$FRONTEND_BUCKET'/*"
    }
  ]
}'

cd ..

# 11. Get deployment URLs
echo "📝 Deployment Summary for $ENVIRONMENT:"
ALB_DNS=$(aws elbv2 describe-load-balancers --names "vidgenius-alb-${ENVIRONMENT}" --region $REGION --query 'LoadBalancers[0].DNSName' --output text)
S3_WEBSITE="http://$FRONTEND_BUCKET.s3-website.$REGION.amazonaws.com"

echo "✅ Backend API: http://$ALB_DNS"
echo "✅ Frontend: $S3_WEBSITE"
echo "✅ Database: $DB_ENDPOINT"
echo "✅ Docker Image: $ECR_URI:$NEW_TAG"

# Cleanup temporary files
rm -f task-definition-${ENVIRONMENT}.json

echo "🎉 VidGenius AI deployed successfully to $ENVIRONMENT!"
echo "⏳ Services may take a few minutes to be fully available."

if [ "$ENVIRONMENT" = "production" ]; then
    echo "🔗 Don't forget to:"
    echo "   1. Set up your domain DNS to point to the ALB"
    echo "   2. Configure SSL certificate in ACM"
    echo "   3. Set up CloudFront distribution for better performance"
    echo "   4. Configure monitoring and alerts"
fi