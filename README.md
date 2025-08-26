# AWS DevOps Lab: Scalable Web Application Deployment

This lab demonstrates how to deploy a scalable web application on AWS using EC2 instances, S3 for static file storage, and CloudWatch for monitoring.

## Learning Objectives

By completing this lab, you will:
1. Learn how to launch and configure EC2 instances for web application hosting
2. Understand how to use S3 for static file storage
3. Implement CloudWatch monitoring and alerts for application performance

## Prerequisites

- AWS Account with appropriate permissions
- AWS CLI installed and configured
- Terraform installed (v1.0.0 or later)
- Basic understanding of web applications and AWS services

## Project Structure

```
.
├── README.md
├── app/                    # Web application code
│   ├── static/            # Static files to be stored in S3
│   └── app.py            # Main application file
├── terraform/             # Infrastructure as Code
│   ├── main.tf           # Main Terraform configuration
│   ├── variables.tf      # Variable definitions
│   ├── outputs.tf        # Output definitions
│   ├── ec2.tf           # EC2 instance configuration
│   ├── s3.tf            # S3 bucket configuration
│   └── cloudwatch.tf    # CloudWatch configuration
└── scripts/              # Helper scripts
    └── user_data.sh     # EC2 instance setup script
```

## Lab Instructions

### 1. Infrastructure Setup

1. Navigate to the terraform directory:
   ```bash
   cd terraform
   ```

2. Initialize Terraform:
   ```bash
   terraform init
   ```

3. Review and apply the configuration:
   ```bash
   terraform plan
   terraform apply
   ```

### 2. Application Deployment

The application will be automatically deployed to the EC2 instances using the user data script.

### 3. Monitoring Setup

CloudWatch monitoring will be automatically configured through Terraform. You can view the metrics in the AWS Console.

## Architecture Overview

- **EC2 Instances**: Host the web application
- **S3 Bucket**: Stores static files (images, CSS, JS)
- **CloudWatch**: Monitors application performance and generates alerts

## Clean Up

To avoid incurring charges, clean up your resources:

```bash
terraform destroy
```

## Troubleshooting

If you encounter any issues:
1. Check the CloudWatch logs
2. Verify security group configurations
3. Ensure IAM permissions are correct

## Additional Resources

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
