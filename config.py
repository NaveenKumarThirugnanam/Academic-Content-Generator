# Configuration file for secrets and environment variables
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    NVIDIA_API_KEY = os.environ.get('NVIDIA_API_KEY', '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')
    NVIDIA_API_URL = os.environ.get('NVIDIA_API_URL', 'https://integrate.api.nvidia.com/v1/chat/completions')
    DB_PATH = os.environ.get('DB_PATH', 'academic_content.db')
