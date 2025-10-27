# Configuration settings
import os

# Password for admin access
ADMIN_PASSWORD = "admin123"

# Email configuration for notifications
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'your_email@gmail.com',
    'sender_password': 'your_app_password',
    'admin_email': 'admin@yourdomain.com'
}

# API Keys (Replace with your actual API keys)
API_KEYS = {
    'virustotal': 'b08753e41ef61863bd3a2e667cc093b41ca12b3b6232be34dfa352a39a9fec55',
    'google_safebrowsing': 'your_google_safebrowsing_api_key',
    'urlscan': 'your_urlscan_api_key',
    'phishing_armor': 'your_phishing_armor_api_key'
}

# Application settings
APP_SETTINGS = {
    'window_title': 'Advanced Website Blocker v2.0',
    'window_size': '900x750',
    'theme_color': '#2C3E50',
    'accent_color': '#3498DB',
    'text_color': '#ECF0F1'
}

# Project Information
PROJECT_INFO = {
    'name': 'Blocking Malicious Websites',
    'description': 'Implementing a Firewall Application to Block Malicious Websites for Security Response',
    'start_date': '29-SEP-2025',
    'end_date': '20-OCT-2025',
    'status': 'Completed',
    'company': 'Supraja Technologies',
    'company_email': 'contact@suprajatechnologies.com',
    'developers': [
        {'name': 'Amala B S', 'emp_id': 'ST#IS#8261', 'email': 'amala.b.swaroop@gmail.com'},
        {'name': 'Bhavana N', 'emp_id': 'ST#IS#8262', 'email': 'bhavana8829@gmail.com'},
        {'name': 'Chandana A', 'emp_id': 'ST#IS#8263', 'email': 'chandugagana7760@gmail.com'},
        {'name': 'Chandana V', 'emp_id': 'ST#IS#8264', 'email': '418chandanav@gmail.com'}
    ]
}