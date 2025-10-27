import random
import string
import hashlib
from cryptography.fernet import Fernet
import base64

class SecurityManager:
    @staticmethod
    def generate_random_password(length=12):
        """Generate a secure random password"""
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        password = ''.join(random.choice(characters) for _ in range(length))
        return password

    @staticmethod
    def hash_password(password):
        """Hash password for storage"""
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def validate_website_url(url):
        """Basic URL validation"""
        if not url:
            return False
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url

    @staticmethod
    def extract_domain(url):
        """Extract domain from URL"""
        if '://' in url:
            url = url.split('://')[1]
        if '/' in url:
            url = url.split('/')[0]
        return url