#!/bin/bash

# Update system and install nginx
sudo yum update -y
sudo yum install -y nginx

# Create environment file with placeholder values
sudo tee /opt/devops-lab/.env << EOL
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY_ID_HERE
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY_HERE
AWS_REGION=us-east-1
S3_BUCKET_NAME=devops-lab-static-files
EOL

# Rest of your configuration...
# Configure services and restart
# ... rest of the script remains the same