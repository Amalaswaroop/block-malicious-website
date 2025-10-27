import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import EMAIL_CONFIG

class EmailSender:
    def __init__(self):
        self.smtp_server = EMAIL_CONFIG['smtp_server']
        self.smtp_port = EMAIL_CONFIG['smtp_port']
        self.sender_email = EMAIL_CONFIG['sender_email']
        self.sender_password = EMAIL_CONFIG['sender_password']

    def send_notification(self, recipient_email, subject, message):
        """Send email notification"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = subject

            # Add message body
            msg.attach(MIMEText(message, 'html'))

            # Create server connection
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            
            # Send email
            text = msg.as_string()
            server.sendmail(self.sender_email, recipient_email, text)
            server.quit()
            
            return True
        except Exception as e:
            print(f"Email sending failed: {e}")
            return False

    def send_block_notification(self, recipient_email, websites_blocked, action="blocked"):
        """Send notification when websites are blocked/unblocked"""
        action_text = "blocked" if action == "blocked" else "unblocked"
        subject = f"Website {action_text.title()} Activity Report"
        
        message = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                <h2 style="color: #2C3E50; text-align: center;">Website {action_text.title()} Activity Report</h2>
                <p>The following websites have been {action_text} on your system:</p>
                <ul style="background: #f8f9fa; padding: 15px; border-radius: 5px;">
        """
        
        for website in websites_blocked:
            message += f"<li style='margin: 5px 0;'><strong>{website}</strong></li>"
        
        message += f"""
                </ul>
                <div style="margin-top: 20px; padding: 15px; background: #e8f4fd; border-radius: 5px;">
                    <p style="margin: 0;"><strong>Security Tool</strong><br>
                    Advanced Website Blocker v2.0<br>
                    Supraja Technologies</p>
                </div>
                <p style="text-align: center; color: #7f8c8d; font-size: 12px; margin-top: 20px;">
                    This is an automated message. Please do not reply.
                </p>
            </div>
        </body>
        </html>
        """
        
        return self.send_notification(recipient_email, subject, message)

    def send_security_report(self, recipient_email, scan_results):
        """Send comprehensive security scan report"""
        subject = "Website Security Scan Report"
        
        safe_count = sum(1 for result in scan_results if result.get('safe', True))
        malicious_count = len(scan_results) - safe_count
        
        message = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                <h2 style="color: #2C3E50; text-align: center;">Security Scan Report</h2>
                <div style="background: {'#d4edda' if malicious_count == 0 else '#f8d7da'}; padding: 15px; border-radius: 5px; margin: 15px 0;">
                    <h3 style="margin: 0; color: {'#155724' if malicious_count == 0 else '#721c24'};">
                        Scan Summary: {safe_count} Safe, {malicious_count} Malicious
                    </h3>
                </div>
        """
        
        for result in scan_results:
            status_color = "#28a745" if result.get('safe', True) else "#dc3545"
            status_text = "SAFE ✓" if result.get('safe', True) else "MALICIOUS ⚠️"
            
            message += f"""
                <div style="border: 1px solid #ddd; border-radius: 5px; padding: 10px; margin: 10px 0;">
                    <h4 style="margin: 0; color: #2C3E50;">{result['url']}</h4>
                    <p style="margin: 5px 0; color: {status_color}; font-weight: bold;">{status_text}</p>
                    <p style="margin: 0; font-size: 12px; color: #6c757d;">
                        Detected by: {result.get('source', 'Unknown')} | 
                        Detections: {result.get('detections', 0)}
                    </p>
                </div>
            """
        
        message += """
                <div style="margin-top: 20px; padding: 15px; background: #e8f4fd; border-radius: 5px;">
                    <p style="margin: 0;"><strong>Advanced Website Blocker v2.0</strong><br>
                    Comprehensive Security Scanning Tool</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return self.send_notification(recipient_email, subject, message)