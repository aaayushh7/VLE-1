import os
from flask import Flask, render_template, send_file, request, jsonify, url_for
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
import logging
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configure S3 client
s3 = boto3.client('s3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=os.getenv('AWS_REGION', 'us-east-1')
)

BUCKET_NAME = os.getenv('S3_BUCKET_NAME')

@app.route('/')
def index():
    """Home page route"""
    try:
        # Get total number of files
        response = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix='uploads/')
        total_files = len(response.get('Contents', []))
        
        return render_template('index.html', total_files=total_files)
    except Exception as e:
        logger.error(f"Error loading index page: {str(e)}")
        return render_template('index.html', error=str(e))

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file uploads to S3"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        # Upload file to S3
        file_key = f'uploads/{datetime.now().strftime("%Y%m%d_%H%M%S")}_{file.filename}'
        s3.upload_fileobj(
            file,
            BUCKET_NAME,
            file_key,
            ExtraArgs={
                'ContentType': file.content_type
            }
        )
        
        # Get the URL for the uploaded file
        url = s3.generate_presigned_url(
            'get_object',
            Params={'Bucket': BUCKET_NAME, 'Key': file_key},
            ExpiresIn=3600
        )
        
        logger.info(f"File uploaded successfully: {file_key}")
        return jsonify({
            'message': 'File uploaded successfully',
            'filename': file.filename,
            'url': url
        }), 200
    except ClientError as e:
        logger.error(f"Error uploading file: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/files')
def list_files():
    """List files in S3 bucket"""
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix='uploads/')
        files = []
        if 'Contents' in response:
            files = [obj['Key'] for obj in response['Contents']]
        return jsonify({'files': files})
    except ClientError as e:
        logger.error(f"Error listing files: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/delete/<path:file_key>', methods=['DELETE'])
def delete_file(file_key):
    """Delete a file from S3"""
    try:
        # Ensure the file key starts with 'uploads/'
        if not file_key.startswith('uploads/'):
            file_key = f'uploads/{file_key}'

        s3.delete_object(Bucket=BUCKET_NAME, Key=file_key)
        logger.info(f"File deleted successfully: {file_key}")
        return jsonify({'message': 'File deleted successfully'}), 200
    except ClientError as e:
        logger.error(f"Error deleting file: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/download/<path:file_key>')
def download_file(file_key):
    """Generate a presigned URL for file download"""
    try:
        # Ensure the file key starts with 'uploads/'
        if not file_key.startswith('uploads/'):
            file_key = f'uploads/{file_key}'

        url = s3.generate_presigned_url(
            'get_object',
            Params={
                'Bucket': BUCKET_NAME,
                'Key': file_key
            },
            ExpiresIn=3600  # URL expires in 1 hour
        )
        return jsonify({'url': url}), 200
    except ClientError as e:
        logger.error(f"Error generating download URL: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/metrics')
def metrics():
    """Get application metrics"""
    try:
        # Get total number of files
        response = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix='uploads/')
        total_files = len(response.get('Contents', []))
        
        # Get today's uploads
        today = datetime.now().strftime("%Y%m%d")
        today_files = len([
            obj for obj in response.get('Contents', [])
            if obj['Key'].split('/')[1].startswith(today)
        ])
        
        return jsonify({
            'total_files': total_files,
            'uploads_today': today_files,
            'status': 'healthy'
        }), 200
    except Exception as e:
        logger.error(f"Error getting metrics: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)