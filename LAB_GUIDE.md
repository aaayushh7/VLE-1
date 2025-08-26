# AWS DevOps Lab Guide

This guide provides step-by-step instructions for setting up and running the AWS DevOps lab, which demonstrates how to deploy a scalable web application using EC2, S3, and CloudWatch.

## Prerequisites

Before starting the lab, ensure you have:

1. An AWS account with appropriate permissions
2. AWS CLI installed and configured
3. Terraform (v1.0.0 or later) installed
4. Git installed
5. A text editor of your choice

## Lab Setup

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd awsDevops
   ```

2. Create an SSH key pair in AWS:
   - Go to EC2 Dashboard in AWS Console
   - Click on "Key Pairs" under "Network & Security"
   - Click "Create Key Pair"
   - Name it "devops-lab-key" (or your preferred name)
   - Download and save the .pem file securely

3. Create a `terraform.tfvars` file:
   ```hcl
   aws_region = "us-west-2"  # or your preferred region
   environment = "dev"
   key_name = "devops-lab-key"  # use the name of your key pair
   app_name = "devops-lab"
   ```

## Deploying the Infrastructure

1. Initialize Terraform:
   ```bash
   cd terraform
   terraform init
   ```

2. Review the planned changes:
   ```bash
   terraform plan
   ```

3. Apply the configuration:
   ```bash
   terraform apply
   ```

4. Note the outputs:
   - EC2 instance public IP
   - S3 bucket name
   - CloudWatch dashboard URL
   - Application URL

## Testing the Application

1. Wait for about 5 minutes for the application to start (the user data script needs time to complete)

2. Access the application:
   ```bash
   # Use the application_url from terraform output
   http://<ec2-public-dns>:5000
   ```

3. Test file upload:
   - Click "Choose File" on the web interface
   - Select any file
   - Click "Upload"
   - The file should appear in the list below

4. Monitor the application:
   - Visit the CloudWatch dashboard URL from terraform output
   - Check the following metrics:
     - CPU Utilization
     - Memory Usage
     - Network Traffic
     - S3 Bucket Size

## Understanding the Components

### Web Application
- Built with Flask
- Handles file uploads to S3
- Provides health check and metrics endpoints
- Uses AWS SDK (boto3) for S3 operations

### Infrastructure
- **VPC**: Isolated network environment
- **EC2**: Hosts the web application
- **S3**: Stores uploaded files
- **CloudWatch**: Monitors application and infrastructure

### Monitoring
- CPU Utilization
- Memory Usage
- Network Traffic
- Application Errors
- Custom Metrics

## Exploring the Code

### Application Code
- `app/app.py`: Main Flask application
- `app/templates/index.html`: Web interface
- `app/requirements.txt`: Python dependencies

### Infrastructure Code
- `terraform/main.tf`: Provider configuration
- `terraform/ec2.tf`: EC2 and networking
- `terraform/s3.tf`: S3 bucket and policies
- `terraform/cloudwatch.tf`: Monitoring setup

### Scripts
- `scripts/user_data.sh`: EC2 instance setup

## Common Issues and Troubleshooting

1. Application not accessible:
   - Check security group rules
   - Verify EC2 instance is running
   - Check instance logs in CloudWatch

2. File upload fails:
   - Verify IAM role permissions
   - Check S3 bucket policies
   - Review application logs

3. Metrics not showing:
   - Ensure CloudWatch agent is running
   - Check IAM permissions
   - Verify metric namespace and dimensions

## Clean Up

To avoid incurring charges, clean up the resources:

```bash
cd terraform
terraform destroy
```

Confirm that all resources are removed in the AWS Console.

## Next Steps

1. Add more features:
   - User authentication
   - File type validation
   - Image processing
   - CDN integration

2. Enhance monitoring:
   - Set up email notifications
   - Add more custom metrics
   - Create detailed dashboards

3. Improve security:
   - Implement WAF
   - Add SSL/TLS
   - Enhance IAM policies

## Additional Resources

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
- [Terraform Documentation](https://www.terraform.io/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
