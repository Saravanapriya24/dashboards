# Main Configuration File

# This file can be used for general project configuration

# For database configuration, see backend/config.py

# Flask Configuration
import os

# Secret key for session management
SECRET_KEY = os.getenv('SECRET_KEY', 'your-default-secret-key')

# Debug mode
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

# Database connection details are in backend/config.py