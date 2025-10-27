import requests
import time
from config import API_KEYS

class SecurityAPIs:
    def __init__(self):
        self.apis = {
            'virustotal': self.check_virustotal,
            'google_safebrowsing': self.check_google_safebrowsing,
            'urlscan': self.check_urlscan,
            'phishing_armor': self.check_phishing_armor
        }

    def check_virustotal(self, url):
        """Check URL using VirusTotal API"""
        try:
            params = {
                'apikey': API_KEYS['virustotal'],
                'resource': url,
            }
            response = requests.get('https://www.virustotal.com/vtapi/v2/url/report', params=params)
            result = response.json()
            
            if result.get('response_code') == 1:
                return {
                    'safe': result.get('positives', 0) == 0,
                    'detections': result.get('positives', 0),
                    'total': result.get('total', 0),
                    'source': 'VirusTotal',
                    'scan_date': result.get('scan_date', 'Unknown')
                }
            return {'safe': True, 'source': 'VirusTotal', 'error': 'No data available'}
        except Exception as e:
            return {'safe': True, 'source': 'VirusTotal', 'error': str(e)}

    def check_google_safebrowsing(self, url):
        """Check URL using Google Safe Browsing API"""
        try:
            if not API_KEYS['google_safebrowsing'] or API_KEYS['google_safebrowsing'] == 'your_google_safebrowsing_api_key':
                return {'safe': True, 'source': 'Google Safe Browsing', 'error': 'API key not configured'}
                
            data = {
                'client': {
                    'clientId': "websiteblocker",
                    'clientVersion': "1.0"
                },
                'threatInfo': {
                    'threatTypes': ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE"],
                    'platformTypes': ["ANY_PLATFORM"],
                    'threatEntryTypes': ["URL"],
                    'threatEntries': [{"url": url}]
                }
            }
            
            response = requests.post(
                f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={API_KEYS['google_safebrowsing']}",
                json=data
            )
            result = response.json()
            
            return {
                'safe': not result.get('matches'),
                'detections': len(result.get('matches', [])),
                'source': 'Google Safe Browsing',
                'threats': [match.get('threatType') for match in result.get('matches', [])]
            }
        except Exception as e:
            return {'safe': True, 'source': 'Google Safe Browsing', 'error': str(e)}

    def check_urlscan(self, url):
        """Check URL using urlscan.io API"""
        try:
            if not API_KEYS['urlscan'] or API_KEYS['urlscan'] == 'your_urlscan_api_key':
                return {'safe': True, 'source': 'URLScan', 'error': 'API key not configured'}
                
            headers = {
                'API-Key': API_KEYS['urlscan'],
                'Content-Type': 'application/json'
            }
            
            data = {
                "url": url,
                "visibility": "public"
            }
            
            response = requests.post('https://urlscan.io/api/v1/scan/', headers=headers, json=data)
            
            if response.status_code == 200:
                result = response.json()
                return {
                    'safe': True,  # Default to safe since we can't get immediate results
                    'source': 'URLScan',
                    'scan_id': result.get('uuid'),
                    'message': 'Scan submitted successfully'
                }
            else:
                return {'safe': True, 'source': 'URLScan', 'error': f'API error: {response.status_code}'}
        except Exception as e:
            return {'safe': True, 'source': 'URLScan', 'error': str(e)}

    def check_phishing_armor(self, url):
        """Check URL using Phishing Armor API (simulated)"""
        try:
            # This is a simulated API - replace with actual Phishing Armor API
            if not API_KEYS['phishing_armor'] or API_KEYS['phishing_armor'] == 'your_phishing_armor_api_key':
                return {'safe': True, 'source': 'Phishing Armor', 'error': 'API key not configured'}
            
            # Simulate API call delay
            time.sleep(0.5)
            
            # Simulate detection based on common malicious patterns
            malicious_patterns = ['phishing', 'malware', 'suspicious']
            is_safe = not any(pattern in url.lower() for pattern in malicious_patterns)
            
            return {
                'safe': is_safe,
                'source': 'Phishing Armor',
                'confidence': 95 if is_safe else 25,
                'risk_level': 'Low' if is_safe else 'High'
            }
        except Exception as e:
            return {'safe': True, 'source': 'Phishing Armor', 'error': str(e)}

    def comprehensive_check(self, url):
        """Perform comprehensive security check using multiple APIs"""
        results = []
        print(f"Scanning {url} with {len(self.apis)} security APIs...")
        
        for api_name, api_function in self.apis.items():
            print(f"Checking with {api_name}...")
            result = api_function(url)
            result['api'] = api_name
            results.append(result)
        
        # Determine overall safety
        unsafe_detections = sum(1 for result in results if not result.get('safe', True))
        suspicious_detections = sum(1 for result in results if result.get('detections', 0) > 0)
        
        overall_safe = unsafe_detections == 0
        
        return {
            'overall_safe': overall_safe,
            'detailed_results': results,
            'unsafe_count': unsafe_detections,
            'suspicious_count': suspicious_detections,
            'total_checks': len(results),
            'confidence': max(0, 100 - (unsafe_detections * 25))  # Confidence score
        }