#!/bin/bash

# Update system and install dependencies
yum update -y
yum install -y python3 python3-pip nginx git

# Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
./aws/install

# Create application directory
mkdir -p /opt/devops-lab
cd /opt/devops-lab

# Create environment file
cat > /opt/devops-lab/.env << EOL
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY_ID_HERE
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY_HERE
AWS_REGION=us-east-1
S3_BUCKET_NAME=devops-lab-static-files
EOL

# Rest of your setup...
# Install Python dependencies
pip3 install -r requirements.txt

# Configure nginx and services
# ... rest of the script remains the same