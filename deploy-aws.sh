#!/bin/bash

# VidGenius AI - AWS Deployment Script
# Optimized for Indian Market (Mumbai Region ap-south-1)

set -e

# Configuration
REGION="ap-south-1"  # Mumbai - closest to Indian users
APP_NAME="vidgenius-ai"
CLUSTER_NAME="vidgenius-cluster"
SERVICE_NAME="vidgenius-backend"
ECR_REPO="vidgenius-ai"

echo "🚀 Deploying VidGenius AI to AWS (Mumbai Region)"

# 1. Create ECR Repository
echo "📦 Creating ECR repository..."
aws ecr create-repository \
    --repository-name $ECR_REPO \
    --region $REGION \
    --image-scanning-configuration scanOnPush=true || echo "Repository already exists"

# Get ECR login
ECR_URI=$(aws ecr describe-repositories --repository-names $ECR_REPO --region $REGION --query 'repositories[0].repositoryUri' --output text)
aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $ECR_URI

# 2. Build and Push Docker Image
echo "🏗️  Building Docker image..."
cd backend
docker build -t $ECR_REPO .
docker tag $ECR_REPO:latest $ECR_URI:latest
docker push $ECR_URI:latest
cd ..

# 3. Create ECS Cluster
echo "⚙️  Creating ECS cluster..."
aws ecs create-cluster \
    --cluster-name $CLUSTER_NAME \
    --capacity-providers FARGATE \
    --default-capacity-provider-strategy capacityProvider=FARGATE,weight=1 \
    --region $REGION || echo "Cluster already exists"

# 4. Create VPC and Security Groups
echo "🔒 Setting up VPC and security groups..."
VPC_ID=$(aws ec2 create-vpc \
    --cidr-block 10.0.0.0/16 \
    --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=vidgenius-vpc}]' \
    --region $REGION \
    --query 'Vpc.VpcId' --output text)

# Create Internet Gateway
IGW_ID=$(aws ec2 create-internet-gateway \
    --tag-specifications 'ResourceType=internet-gateway,Tags=[{Key=Name,Value=vidgenius-igw}]' \
    --region $REGION \
    --query 'InternetGateway.InternetGatewayId' --output text)

aws ec2 attach-internet-gateway --vpc-id $VPC_ID --internet-gateway-id $IGW_ID --region $REGION

# Create Subnets
SUBNET1_ID=$(aws ec2 create-subnet \
    --vpc-id $VPC_ID \
    --cidr-block 10.0.1.0/24 \
    --availability-zone ap-south-1a \
    --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=vidgenius-subnet-1}]' \
    --region $REGION \
    --query 'Subnet.SubnetId' --output text)

SUBNET2_ID=$(aws ec2 create-subnet \
    --vpc-id $VPC_ID \
    --cidr-block 10.0.2.0/24 \
    --availability-zone ap-south-1b \
    --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=vidgenius-subnet-2}]' \
    --region $REGION \
    --query 'Subnet.SubnetId' --output text)

# Create Route Table
ROUTE_TABLE_ID=$(aws ec2 create-route-table \
    --vpc-id $VPC_ID \
    --tag-specifications 'ResourceType=route-table,Tags=[{Key=Name,Value=vidgenius-rt}]' \
    --region $REGION \
    --query 'RouteTable.RouteTableId' --output text)

aws ec2 create-route --route-table-id $ROUTE_TABLE_ID --destination-cidr-block 0.0.0.0/0 --gateway-id $IGW_ID --region $REGION
aws ec2 associate-route-table --subnet-id $SUBNET1_ID --route-table-id $ROUTE_TABLE_ID --region $REGION
aws ec2 associate-route-table --subnet-id $SUBNET2_ID --route-table-id $ROUTE_TABLE_ID --region $REGION

# Create Security Group
SG_ID=$(aws ec2 create-security-group \
    --group-name vidgenius-sg \
    --description "Security group for VidGenius AI" \
    --vpc-id $VPC_ID \
    --region $REGION \
    --query 'GroupId' --output text)

aws ec2 authorize-security-group-ingress --group-id $SG_ID --protocol tcp --port 8000 --cidr 0.0.0.0/0 --region $REGION
aws ec2 authorize-security-group-ingress --group-id $SG_ID --protocol tcp --port 443 --cidr 0.0.0.0/0 --region $REGION
aws ec2 authorize-security-group-ingress --group-id $SG_ID --protocol tcp --port 80 --cidr 0.0.0.0/0 --region $REGION

# 5. Create RDS PostgreSQL Database
echo "🗄️  Creating RDS PostgreSQL database..."
DB_SUBNET_GROUP="vidgenius-db-subnet-group"
aws rds create-db-subnet-group \
    --db-subnet-group-name $DB_SUBNET_GROUP \
    --db-subnet-group-description "Subnet group for VidGenius AI database" \
    --subnet-ids $SUBNET1_ID $SUBNET2_ID \
    --region $REGION || echo "DB subnet group already exists"

aws rds create-db-instance \
    --db-instance-identifier vidgenius-db \
    --db-instance-class db.t3.micro \
    --engine postgres \
    --master-username vidgenius \
    --master-user-password VidGenius2024! \
    --allocated-storage 20 \
    --vpc-security-group-ids $SG_ID \
    --db-subnet-group-name $DB_SUBNET_GROUP \
    --backup-retention-period 7 \
    --storage-encrypted \
    --region $REGION || echo "Database already exists"

# 6. Create ElastiCache Redis
echo "⚡ Creating ElastiCache Redis..."
CACHE_SUBNET_GROUP="vidgenius-cache-subnet-group"
aws elasticache create-cache-subnet-group \
    --cache-subnet-group-name $CACHE_SUBNET_GROUP \
    --cache-subnet-group-description "Cache subnet group for VidGenius AI" \
    --subnet-ids $SUBNET1_ID $SUBNET2_ID \
    --region $REGION || echo "Cache subnet group already exists"

aws elasticache create-cache-cluster \
    --cache-cluster-id vidgenius-redis \
    --engine redis \
    --cache-node-type cache.t3.micro \
    --num-cache-nodes 1 \
    --cache-subnet-group-name $CACHE_SUBNET_GROUP \
    --security-group-ids $SG_ID \
    --region $REGION || echo "Redis cluster already exists"

# 7. Create S3 Bucket for file storage
echo "🪣 Creating S3 bucket..."
aws s3 mb s3://vidgenius-ai-storage-mumbai --region $REGION || echo "S3 bucket already exists"

# Enable versioning and encryption
aws s3api put-bucket-versioning --bucket vidgenius-ai-storage-mumbai --versioning-configuration Status=Enabled --region $REGION
aws s3api put-bucket-encryption --bucket vidgenius-ai-storage-mumbai \
    --server-side-encryption-configuration '{
        "Rules": [
            {
                "ApplyServerSideEncryptionByDefault": {
                    "SSEAlgorithm": "AES256"
                }
            }
        ]
    }' --region $REGION

# 8. Create Secrets Manager secrets
echo "🔐 Creating secrets..."
aws secretsmanager create-secret \
    --name "vidgenius/database-url" \
    --description "Database URL for VidGenius AI" \
    --secret-string "postgresql://vidgenius:VidGenius2024!@vidgenius-db.cluster-xyz.ap-south-1.rds.amazonaws.com:5432/vidgenius" \
    --region $REGION || echo "Database URL secret already exists"

aws secretsmanager create-secret \
    --name "vidgenius/secret-key" \
    --description "Secret key for VidGenius AI" \
    --generate-secret-string '{"SecretStringTemplate":"{}","GenerateStringKey":"secret","PasswordLength":32,"ExcludeCharacters":"\"@/\\"}' \
    --region $REGION || echo "Secret key already exists"

# 9. Create Application Load Balancer
echo "⚖️  Creating Application Load Balancer..."
ALB_ARN=$(aws elbv2 create-load-balancer \
    --name vidgenius-alb \
    --subnets $SUBNET1_ID $SUBNET2_ID \
    --security-groups $SG_ID \
    --region $REGION \
    --query 'LoadBalancers[0].LoadBalancerArn' --output text)

TARGET_GROUP_ARN=$(aws elbv2 create-target-group \
    --name vidgenius-targets \
    --protocol HTTP \
    --port 8000 \
    --vpc-id $VPC_ID \
    --target-type ip \
    --health-check-path "/health" \
    --region $REGION \
    --query 'TargetGroups[0].TargetGroupArn' --output text)

aws elbv2 create-listener \
    --load-balancer-arn $ALB_ARN \
    --protocol HTTP \
    --port 80 \
    --default-actions Type=forward,TargetGroupArn=$TARGET_GROUP_ARN \
    --region $REGION

# 10. Update Task Definition with actual ECR URI
sed -i '' "s/YOUR_ACCOUNT.dkr.ecr.ap-south-1.amazonaws.com\/vidgenius-ai:latest/$ECR_URI:latest/g" aws-task-definition.json

# Register Task Definition
aws ecs register-task-definition \
    --cli-input-json file://aws-task-definition.json \
    --region $REGION

# 11. Create ECS Service
echo "🔄 Creating ECS service..."
aws ecs create-service \
    --cluster $CLUSTER_NAME \
    --service-name $SERVICE_NAME \
    --task-definition vidgenius-ai-backend:1 \
    --desired-count 2 \
    --launch-type FARGATE \
    --network-configuration "awsvpcConfiguration={subnets=[$SUBNET1_ID,$SUBNET2_ID],securityGroups=[$SG_ID],assignPublicIp=ENABLED}" \
    --load-balancers "targetGroupArn=$TARGET_GROUP_ARN,containerName=vidgenius-backend,containerPort=8000" \
    --region $REGION || echo "Service already exists"

# 12. Deploy Frontend to S3 + CloudFront
echo "🌐 Deploying frontend to S3 and CloudFront..."
cd frontend
npm run build
aws s3 sync out/ s3://vidgenius-ai-frontend-mumbai --region $REGION
cd ..

# Create CloudFront distribution
aws cloudfront create-distribution \
    --distribution-config '{
        "CallerReference": "vidgenius-'$(date +%s)'",
        "Comment": "VidGenius AI Frontend Distribution",
        "Origins": {
            "Quantity": 1,
            "Items": [
                {
                    "Id": "S3-vidgenius-ai-frontend-mumbai",
                    "DomainName": "vidgenius-ai-frontend-mumbai.s3.ap-south-1.amazonaws.com",
                    "S3OriginConfig": {
                        "OriginAccessIdentity": ""
                    }
                }
            ]
        },
        "DefaultCacheBehavior": {
            "TargetOriginId": "S3-vidgenius-ai-frontend-mumbai",
            "ViewerProtocolPolicy": "redirect-to-https",
            "MinTTL": 0,
            "ForwardedValues": {
                "QueryString": false,
                "Cookies": {"Forward": "none"}
            }
        },
        "Enabled": true
    }' --region $REGION

echo "✅ Deployment Complete!"
echo ""
echo "🔗 Resources Created:"
echo "   • ECS Cluster: $CLUSTER_NAME"
echo "   • ECR Repository: $ECR_URI"
echo "   • RDS Database: vidgenius-db"
echo "   • Redis Cache: vidgenius-redis"
echo "   • S3 Buckets: vidgenius-ai-storage-mumbai, vidgenius-ai-frontend-mumbai"
echo "   • VPC: $VPC_ID"
echo ""
echo "📋 Next Steps:"
echo "   1. Update your domain DNS to point to the Load Balancer"
echo "   2. Configure SSL certificate in ACM"
echo "   3. Update frontend API URLs to production endpoints"
echo "   4. Set up monitoring with CloudWatch"
echo "   5. Configure auto-scaling policies"
echo ""
echo "💡 Get Load Balancer DNS:"
echo "   aws elbv2 describe-load-balancers --load-balancer-arns $ALB_ARN --query 'LoadBalancers[0].DNSName' --output text --region $REGION"