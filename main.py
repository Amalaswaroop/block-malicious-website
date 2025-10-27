import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import platform
import os
import threading
from datetime import datetime
import sys
import os

# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import ADMIN_PASSWORD, APP_SETTINGS, EMAIL_CONFIG
from utils.security import SecurityManager
from utils.email_sender import EmailSender
from utils.api_handlers import SecurityAPIs
from utils.project_info import ProjectInfoWindow

class AdvancedWebsiteBlocker:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_SETTINGS['window_title'])
        self.root.geometry(APP_SETTINGS['window_size'])
        self.root.configure(bg=APP_SETTINGS['theme_color'])
        
        # Initialize components
        self.security_manager = SecurityManager()
        self.email_sender = EmailSender()
        self.api_handler = SecurityAPIs()
        
        # Track blocked websites
        self.blocked_websites = self.load_blocked_websites()
        self.uploaded_websites = []
        
        # Create UI
        self.create_ui()
        self.create_menu_bar()
        
    def create_ui(self):
        # Create notebook for tabs
        style = ttk.Style()
        style.configure('TNotebook', background=APP_SETTINGS['theme_color'])
        style.configure('TNotebook.Tab', font=('Arial', 10, 'bold'), padding=[10, 5])
        
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab(notebook)
        self.create_website_check_tab(notebook)
        self.create_block_management_tab(notebook)
        self.create_bulk_operations_tab(notebook)
        self.create_settings_tab(notebook)
        
    def create_dashboard_tab(self, notebook):
        """Create dashboard tab with overview"""
        dashboard_frame = ttk.Frame(notebook)
        notebook.add(dashboard_frame, text="Dashboard")
        
        # Header
        header_frame = tk.Frame(dashboard_frame, bg=APP_SETTINGS['theme_color'])
        header_frame.pack(fill='x', pady=20)
        
        tk.Label(header_frame, text="Website Security Dashboard", 
                font=('Arial', 20, 'bold'), fg='white', bg=APP_SETTINGS['theme_color']).pack()
        
        tk.Label(header_frame, text="Comprehensive Malicious Website Detection & Blocking System",
                font=('Arial', 12), fg=APP_SETTINGS['text_color'], bg=APP_SETTINGS['theme_color']).pack(pady=5)
        
        # Stats Frame
        stats_frame = tk.Frame(dashboard_frame, bg='#34495E', relief='raised', bd=2)
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        stats_data = [
            ("Blocked Websites", len(self.blocked_websites), "#E74C3C"),
            ("Security APIs", "4 Integrated", "#3498DB"),
            ("Features", "12+ Tools", "#9B59B6"),
            ("Platform", platform.system(), "#27AE60")
        ]
        
        for i, (title, value, color) in enumerate(stats_data):
            stat_frame = tk.Frame(stats_frame, bg='#34495E')
            stat_frame.grid(row=0, column=i, padx=10, pady=15, sticky='nsew')
            
            tk.Label(stat_frame, text=value, font=('Arial', 16, 'bold'),
                    fg=color, bg='#34495E').pack()
            tk.Label(stat_frame, text=title, font=('Arial', 10),
                    fg='white', bg='#34495E').pack()
        
        # Quick Actions
        actions_frame = tk.LabelFrame(dashboard_frame, text="Quick Actions", 
                                     font=('Arial', 12, 'bold'), fg='white', bg=APP_SETTINGS['theme_color'])
        actions_frame.pack(fill='x', padx=20, pady=10)
        
        actions = [
            ("🔍 Scan Website", self.show_scan_tab),
            ("🚫 Block Website", self.show_block_tab),
            ("📁 Bulk Upload", self.show_bulk_tab),
            ("📊 View Reports", self.show_project_info)
        ]
        
        action_buttons_frame = tk.Frame(actions_frame, bg=APP_SETTINGS['theme_color'])
        action_buttons_frame.pack(pady=10)
        
        for text, command in actions:
            btn = tk.Button(action_buttons_frame, text=text, command=command,
                          bg=APP_SETTINGS['accent_color'], fg='white',
                          font=('Arial', 10, 'bold'), padx=15, pady=8)
            btn.pack(side='left', padx=5)
    
    def create_website_check_tab(self, notebook):
        # Website Check Tab
        check_frame = ttk.Frame(notebook)
        notebook.add(check_frame, text="Security Check")
        
        # Title
        title_label = tk.Label(check_frame, text="Website Security Scanner", 
                              font=('Arial', 16, 'bold'), fg='white', bg=APP_SETTINGS['theme_color'])
        title_label.pack(pady=10)
        
        # URL Entry
        url_frame = ttk.Frame(check_frame)
        url_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(url_frame, text="Website URL:", font=('Arial', 11), 
                fg='white', bg=APP_SETTINGS['theme_color']).pack(side='left')
        
        self.url_entry = tk.Entry(url_frame, font=('Arial', 11), width=40)
        self.url_entry.pack(side='left', padx=10)
        self.url_entry.bind('<Return>', lambda e: self.check_website_security())
        
        # Check Button
        check_button = tk.Button(url_frame, text="Scan Website", 
                                command=self.check_website_security,
                                bg=APP_SETTINGS['accent_color'], fg='white',
                                font=('Arial', 11, 'bold'), padx=20)
        check_button.pack(side='left', padx=10)
        
        # Progress bar
        self.progress = ttk.Progressbar(check_frame, mode='indeterminate')
        self.progress.pack(fill='x', padx=20, pady=5)
        
        # Results Area
        results_frame = ttk.LabelFrame(check_frame, text="Scan Results")
        results_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=15, 
                                                     font=('Consolas', 9))
        self.results_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Action Buttons
        action_frame = ttk.Frame(check_frame)
        action_frame.pack(fill='x', padx=20, pady=10)
        
        self.block_button = tk.Button(action_frame, text="🚫 Block This Website", 
                                     command=self.block_single_website,
                                     state='disabled',
                                     bg='#E74C3C', fg='white',
                                     font=('Arial', 11, 'bold'))
        self.block_button.pack(side='left', padx=5)
        
        self.generate_pass_button = tk.Button(action_frame, text="🔐 Generate Password", 
                                            command=self.generate_random_password,
                                            bg='#27AE60', fg='white',
                                            font=('Arial', 11))
        self.generate_pass_button.pack(side='left', padx=5)
        
        clear_btn = tk.Button(action_frame, text="🗑️ Clear Results", 
                             command=self.clear_results,
                             bg='#95A5A6', fg='white',
                             font=('Arial', 11))
        clear_btn.pack(side='left', padx=5)
        
    def create_block_management_tab(self, notebook):
        # Block Management Tab
        block_frame = ttk.Frame(notebook)
        notebook.add(block_frame, text="Block Management")
        
        # Website Entry
        website_frame = ttk.Frame(block_frame)
        website_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(website_frame, text="Website:", font=('Arial', 11),
                fg='white', bg=APP_SETTINGS['theme_color']).grid(row=0, column=0, sticky='w')
        
        self.website_entry = tk.Entry(website_frame, font=('Arial', 11), width=30)
        self.website_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Password Entry
        tk.Label(website_frame, text="Admin Password:", font=('Arial', 11),
                fg='white', bg=APP_SETTINGS['theme_color']).grid(row=1, column=0, sticky='w')
        
        self.password_entry = tk.Entry(website_frame, font=('Arial', 11), 
                                      width=30, show='*')
        self.password_entry.grid(row=1, column=1, padx=10, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(block_frame)
        button_frame.pack(pady=20)
        
        block_btn = tk.Button(button_frame, text="🚫 Block Website", 
                             command=self.block_website,
                             bg='#E74C3C', fg='white',
                             font=('Arial', 11, 'bold'), padx=20)
        block_btn.grid(row=0, column=0, padx=10)
        
        unblock_btn = tk.Button(button_frame, text="✅ Unblock Website", 
                               command=self.unblock_website,
                               bg='#3498DB', fg='white',
                               font=('Arial', 11, 'bold'), padx=20)
        unblock_btn.grid(row=0, column=1, padx=10)
        
        # Blocked Websites List
        list_frame = ttk.LabelFrame(block_frame, text="Currently Blocked Websites")
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Listbox with scrollbar
        list_container = tk.Frame(list_frame)
        list_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.blocked_listbox = tk.Listbox(list_container, font=('Arial', 10), height=10)
        scrollbar = tk.Scrollbar(list_container, orient='vertical')
        
        self.blocked_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.blocked_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.blocked_listbox.yview)
        
        self.update_blocked_list()
        
    def create_bulk_operations_tab(self, notebook):
        # Bulk Operations Tab
        bulk_frame = ttk.Frame(notebook)
        notebook.add(bulk_frame, text="Bulk Operations")
        
        # File Upload Section
        upload_frame = ttk.LabelFrame(bulk_frame, text="📁 Bulk Website Upload")
        upload_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(upload_frame, text="Upload text file with websites (one per line):",
                font=('Arial', 11), fg='white', bg=APP_SETTINGS['theme_color']).pack(anchor='w', pady=5)
        
        upload_btn = tk.Button(upload_frame, text="📂 Choose File", 
                              command=self.upload_website_list,
                              bg=APP_SETTINGS['accent_color'], fg='white',
                              font=('Arial', 11), padx=20)
        upload_btn.pack(pady=10)
        
        self.upload_status = tk.Label(upload_frame, text="No file selected", 
                                     font=('Arial', 10), fg='gray', bg=APP_SETTINGS['theme_color'])
        self.upload_status.pack()
        
        # Bulk Actions
        action_frame = ttk.LabelFrame(bulk_frame, text="🛠️ Bulk Actions")
        action_frame.pack(fill='x', padx=20, pady=10)
        
        bulk_block_btn = tk.Button(action_frame, text="🚫 Block All Websites", 
                                  command=self.bulk_block_websites,
                                  bg='#E74C3C', fg='white',
                                  font=('Arial', 11, 'bold'))
        bulk_block_btn.pack(side='left', padx=10, pady=10)
        
        bulk_check_btn = tk.Button(action_frame, text="🔍 Security Check All", 
                                  command=self.bulk_security_check,
                                  bg='#F39C12', fg='white',
                                  font=('Arial', 11, 'bold'))
        bulk_check_btn.pack(side='left', padx=10, pady=10)
        
        # Email Notification
        email_frame = tk.Frame(action_frame, bg=APP_SETTINGS['theme_color'])
        email_frame.pack(side='left', padx=20)
        
        self.email_var = tk.BooleanVar()
        email_check = tk.Checkbutton(email_frame, text="📧 Send Email Report", 
                                    variable=self.email_var,
                                    font=('Arial', 10),
                                    fg='white', bg=APP_SETTINGS['theme_color'])
        email_check.pack()
        
        # Results Area
        self.bulk_results = scrolledtext.ScrolledText(bulk_frame, height=12, 
                                                     font=('Consolas', 9))
        self.bulk_results.pack(fill='both', expand=True, padx=20, pady=10)
        
    def create_settings_tab(self, notebook):
        # Settings Tab
        settings_frame = ttk.Frame(notebook)
        notebook.add(settings_frame, text="Settings")
        
        # Email Settings
        email_frame = ttk.LabelFrame(settings_frame, text="📧 Email Notifications")
        email_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(email_frame, text="Admin Email:", font=('Arial', 11),
                fg='white', bg=APP_SETTINGS['theme_color']).grid(row=0, column=0, sticky='w', pady=5)
        
        self.admin_email_entry = tk.Entry(email_frame, font=('Arial', 11), width=30)
        self.admin_email_entry.insert(0, EMAIL_CONFIG['admin_email'])
        self.admin_email_entry.grid(row=0, column=1, padx=10, pady=5)
        
        test_email_btn = tk.Button(email_frame, text="Send Test Email", 
                                  command=self.test_email_settings,
                                  bg=APP_SETTINGS['accent_color'], fg='white',
                                  font=('Arial', 10))
        test_email_btn.grid(row=1, column=1, pady=10)
        
        # Security Settings
        security_frame = ttk.LabelFrame(settings_frame, text="🔐 Security Settings")
        security_frame.pack(fill='x', padx=20, pady=10)
        
        change_pass_btn = tk.Button(security_frame, text="Change Admin Password", 
                                   command=self.change_admin_password,
                                   bg='#27AE60', fg='white',
                                   font=('Arial', 11))
        change_pass_btn.pack(pady=5)
        
        # Project Info Button
        project_info_btn = tk.Button(security_frame, text="📋 Project Information", 
                                    command=self.show_project_info,
                                    bg='#9B59B6', fg='white',
                                    font=('Arial', 11, 'bold'))
        project_info_btn.pack(pady=10)
        
        # System Info
        info_frame = ttk.LabelFrame(settings_frame, text="💻 System Information")
        info_frame.pack(fill='x', padx=20, pady=10)
        
        system_info = f"Operating System: {platform.system()} {platform.release()}"
        tk.Label(info_frame, text=system_info, font=('Arial', 10),
                fg='white', bg=APP_SETTINGS['theme_color']).pack(anchor='w', pady=2)
        
        hosts_path = self.get_hosts_path()
        tk.Label(info_frame, text=f"Hosts File: {hosts_path}", font=('Arial', 10),
                fg='white', bg=APP_SETTINGS['theme_color']).pack(anchor='w', pady=2)
        
        python_version = f"Python Version: {platform.python_version()}"
        tk.Label(info_frame, text=python_version, font=('Arial', 10),
                fg='white', bg=APP_SETTINGS['theme_color']).pack(anchor='w', pady=2)
        
    def create_menu_bar(self):
        """Create application menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Blocked List", command=self.export_blocked_list)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Generate Password", command=self.generate_random_password)
        tools_menu.add_command(label="Clear All Blocks", command=self.clear_all_blocks)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Project Information", command=self.show_project_info)
        help_menu.add_separator()
        help_menu.add_command(label="About", command=self.show_about)
    
    def show_project_info(self):
        """Display project information window"""
        ProjectInfoWindow(self.root)
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About", "Advanced Website Blocker v2.0\n\n"
                            "A comprehensive security tool for detecting and blocking malicious websites.\n"
                            "Developed by Supraja Technologies Internship Team.")
    
    def show_scan_tab(self):
        """Switch to scan tab"""
        self.root.nametowidget('.!notebook').select(1)
    
    def show_block_tab(self):
        """Switch to block tab"""
        self.root.nametowidget('.!notebook').select(2)
    
    def show_bulk_tab(self):
        """Switch to bulk operations tab"""
        self.root.nametowidget('.!notebook').select(3)
    
    # ... (Include all the other methods from the previous implementation: check_website_security, block_website, unblock_website, etc.)
    # Add all the remaining methods from the previous code here

    def check_website_security(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Warning", "Please enter a website URL")
            return
        
        # Validate and format URL
        formatted_url = self.security_manager.validate_website_url(url)
        if not formatted_url:
            messagebox.showerror("Error", "Please enter a valid website URL")
            return
        
        # Run in separate thread to avoid UI freezing
        self.progress.start()
        threading.Thread(target=self._perform_security_check, args=(formatted_url,), daemon=True).start()
    
    def _perform_security_check(self, url):
        try:
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, f"🔍 Scanning: {url}\n")
            self.results_text.insert(tk.END, "="*60 + "\n\n")
            
            result = self.api_handler.comprehensive_check(url)
            
            # Display results
            self.results_text.insert(tk.END, f"Overall Security Status: ")
            if result['overall_safe']:
                self.results_text.insert(tk.END, "SAFE ✅\n", "safe")
            else:
                self.results_text.insert(tk.END, "MALICIOUS ⚠️\n", "unsafe")
            
            self.results_text.insert(tk.END, f"Confidence Score: {result['confidence']}%\n")
            self.results_text.insert(tk.END, f"Security APIs Used: {result['total_checks']}\n")
            self.results_text.insert(tk.END, f"Malicious Detections: {result['unsafe_count']}\n\n")
            
            self.results_text.insert(tk.END, "Detailed Results:\n")
            self.results_text.insert(tk.END, "-"*40 + "\n")
            
            for detail in result['detailed_results']:
                self.results_text.insert(tk.END, f"\n🔹 {detail['source']}:\n")
                if detail.get('safe', True):
                    self.results_text.insert(tk.END, "   Status: Safe ✅\n", "safe")
                else:
                    self.results_text.insert(tk.END, f"   Status: Unsafe ❌\n", "unsafe")
                    self.results_text.insert(tk.END, f"   Detections: {detail.get('detections', 0)}\n")
                
                if detail.get('error'):
                    self.results_text.insert(tk.END, f"   Note: {detail['error']}\n", "warning")
                elif detail.get('scan_date'):
                    self.results_text.insert(tk.END, f"   Scan Date: {detail['scan_date']}\n")
            
            # Enable block button if unsafe
            self.root.after(0, lambda: self.block_button.config(
                state='normal' if not result['overall_safe'] else 'disabled'
            ))
            
        except Exception as e:
            self.results_text.insert(tk.END, f"\n❌ Error during scan: {str(e)}\n", "error")
        finally:
            self.root.after(0, self.progress.stop)
    
    def block_website(self):
        if not self.validate_inputs():
            return
        
        website = self.website_entry.get().strip()
        formatted_website = self.security_manager.extract_domain(website)
        
        if self.modify_hosts_file(formatted_website, block=True):
            self.blocked_websites.append(formatted_website)
            self.save_blocked_websites()
            self.update_blocked_list()
            messagebox.showinfo("Success", f"Website '{formatted_website}' blocked successfully!")
            
            # Send email notification if enabled
            if hasattr(self, 'email_var') and self.email_var.get():
                self.email_sender.send_block_notification(
                    self.admin_email_entry.get(), 
                    [formatted_website],
                    "blocked"
                )
    
    def unblock_website(self):
        if not self.validate_inputs():
            return
        
        website = self.website_entry.get().strip()
        formatted_website = self.security_manager.extract_domain(website)
        
        if self.modify_hosts_file(formatted_website, block=False):
            if formatted_website in self.blocked_websites:
                self.blocked_websites.remove(formatted_website)
            self.save_blocked_websites()
            self.update_blocked_list()
            messagebox.showinfo("Success", f"Website '{formatted_website}' unblocked successfully!")
    
    def block_single_website(self):
        website = self.url_entry.get().strip()
        formatted_website = self.security_manager.extract_domain(website)
        self.website_entry.delete(0, tk.END)
        self.website_entry.insert(0, formatted_website)
        self.block_website()
    
    def upload_website_list(self):
        file_path = filedialog.askopenfilename(
            title="Select websites file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r') as file:
                    websites = [line.strip() for line in file.readlines() if line.strip()]
                    # Extract domains from URLs
                    self.uploaded_websites = [self.security_manager.extract_domain(url) for url in websites]
                
                self.upload_status.config(text=f"Loaded {len(self.uploaded_websites)} websites")
                self.bulk_results.delete(1.0, tk.END)
                self.bulk_results.insert(tk.END, f"📁 Loaded {len(self.uploaded_websites)} websites:\n")
                self.bulk_results.insert(tk.END, "="*50 + "\n")
                for website in self.uploaded_websites:
                    self.bulk_results.insert(tk.END, f"• {website}\n")
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read file: {str(e)}")
    
    def bulk_block_websites(self):
        if not hasattr(self, 'uploaded_websites') or not self.uploaded_websites:
            messagebox.showwarning("Warning", "Please upload a website list first")
            return
        
        success_count = 0
        failed_websites = []
        
        for website in self.uploaded_websites:
            if self.modify_hosts_file(website, block=True):
                success_count += 1
                if website not in self.blocked_websites:
                    self.blocked_websites.append(website)
            else:
                failed_websites.append(website)
        
        self.save_blocked_websites()
        self.update_blocked_list()
        
        # Update results
        self.bulk_results.insert(tk.END, f"\n🚫 Blocking Results:\n")
        self.bulk_results.insert(tk.END, f"✅ Successfully blocked: {success_count} websites\n")
        if failed_websites:
            self.bulk_results.insert(tk.END, f"❌ Failed: {len(failed_websites)} websites\n")
            for failed in failed_websites:
                self.bulk_results.insert(tk.END, f"   - {failed}\n")
        
        # Send email report
        if self.email_var.get() and success_count > 0:
            self.email_sender.send_block_notification(
                self.admin_email_entry.get(),
                [site for site in self.uploaded_websites if site not in failed_websites],
                "blocked"
            )
    
    def bulk_security_check(self):
        if not hasattr(self, 'uploaded_websites') or not self.uploaded_websites:
            messagebox.showwarning("Warning", "Please upload a website list first")
            return
        
        threading.Thread(target=self._perform_bulk_security_check, daemon=True).start()
    
    def _perform_bulk_security_check(self):
        self.bulk_results.delete(1.0, tk.END)
        self.bulk_results.insert(tk.END, "🔍 Starting bulk security check...\n")
        self.bulk_results.insert(tk.END, "="*60 + "\n\n")
        
        safe_count = 0
        unsafe_count = 0
        scan_results = []
        
        for i, website in enumerate(self.uploaded_websites, 1):
            self.bulk_results.insert(tk.END, f"{i}. Checking: {website}\n")
            
            try:
                result = self.api_handler.comprehensive_check(website)
                result['url'] = website
                scan_results.append(result)
                
                if result['overall_safe']:
                    self.bulk_results.insert(tk.END, "   Result: SAFE ✅\n", "safe")
                    safe_count += 1
                else:
                    self.bulk_results.insert(tk.END, "   Result: MALICIOUS ⚠️\n", "unsafe")
                    unsafe_count += 1
                    
            except Exception as e:
                self.bulk_results.insert(tk.END, f"   ❌ Error: {str(e)}\n", "error")
        
        self.bulk_results.insert(tk.END, f"\n{'='*60}\n")
        self.bulk_results.insert(tk.END, f"📊 Summary: {safe_count} safe, {unsafe_count} malicious\n")
        
        # Send email report if requested
        if self.email_var.get():
            self.email_sender.send_security_report(
                self.admin_email_entry.get(),
                scan_results
            )
    
    def generate_random_password(self):
        password = self.security_manager.generate_random_password()
        messagebox.showinfo("Generated Password", 
                          f"🔐 Your secure random password:\n\n{password}\n\n"
                          f"Password strength: Strong\nLength: {len(password)} characters\n\n"
                          "Copy this password for future use.")
    
    def change_admin_password(self):
        new_password = tk.simpledialog.askstring("Change Password", 
                                               "Enter new admin password:", 
                                               show='*')
        if new_password:
            if len(new_password) >= 8:
                global ADMIN_PASSWORD
                ADMIN_PASSWORD = new_password
                messagebox.showinfo("Success", "Admin password updated successfully!")
            else:
                messagebox.showerror("Error", "Password must be at least 8 characters long")
    
    def test_email_settings(self):
        try:
            if self.email_sender.send_notification(
                self.admin_email_entry.get(),
                "Test Email - Advanced Website Blocker",
                "This is a test email from the Advanced Website Blocker tool.\n\n"
                "If you received this email, your email settings are configured correctly."
            ):
                messagebox.showinfo("Success", "✅ Test email sent successfully!")
            else:
                messagebox.showerror("Error", "❌ Failed to send test email")
        except Exception as e:
            messagebox.showerror("Error", f"❌ Email test failed: {str(e)}")
    
    def validate_inputs(self):
        if not self.website_entry.get().strip():
            messagebox.showerror("Error", "Please enter a website")
            return False
        
        if not self.password_entry.get():
            messagebox.showerror("Error", "Please enter the admin password")
            return False
        
        if self.password_entry.get() != ADMIN_PASSWORD:
            messagebox.showerror("Error", "Invalid admin password")
            return False
        
        return True
    
    def get_hosts_path(self):
        system_name = platform.system()
        if system_name == "Windows":
            return r"C:\Windows\System32\drivers\etc\hosts"
        elif system_name in ["Linux", "Darwin"]:
            return "/etc/hosts"
        else:
            return "Unsupported OS"
    
    def modify_hosts_file(self, website, block=True):
        try:
            hosts_path = self.get_hosts_path()
            
            # Read current hosts file
            with open(hosts_path, 'r') as file:
                lines = file.readlines()
            
            # Modify content
            if block:
                # Add blocking entry
                entry = f"127.0.0.1 {website}\n"
                entry_alt = f"127.0.0.1 www.{website}\n"
                
                # Check if already blocked
                if any(website in line for line in lines):
                    messagebox.showwarning("Warning", f"Website '{website}' is already blocked")
                    return True
                
                with open(hosts_path, 'a') as file:
                    file.write(entry)
                    file.write(entry_alt)
            else:
                # Remove blocking entry
                with open(hosts_path, 'w') as file:
                    for line in lines:
                        if website not in line and f"www.{website}" not in line:
                            file.write(line)
            
            return True
            
        except PermissionError:
            messagebox.showerror("Permission Error", 
                               "Please run the application as administrator to modify hosts file")
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to modify hosts file: {str(e)}")
            return False
    
    def load_blocked_websites(self):
        try:
            with open('blocked_websites.txt', 'r') as file:
                return [line.strip() for line in file.readlines() if line.strip()]
        except FileNotFoundError:
            return []
    
    def save_blocked_websites(self):
        with open('blocked_websites.txt', 'w') as file:
            for website in self.blocked_websites:
                file.write(website + '\n')
    
    def update_blocked_list(self):
        self.blocked_listbox.delete(0, tk.END)
        for website in self.blocked_websites:
            self.blocked_listbox.insert(tk.END, website)
    
    def clear_results(self):
        self.results_text.delete(1.0, tk.END)
    
    def export_blocked_list(self):
        """Export blocked websites list to file"""
        if not self.blocked_websites:
            messagebox.showwarning("Warning", "No blocked websites to export")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w') as file:
                    file.write("# Blocked Websites List\n")
                    file.write(f"# Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    file.write("# Advanced Website Blocker v2.0\n\n")
                    for website in self.blocked_websites:
                        file.write(f"{website}\n")
                messagebox.showinfo("Success", f"Blocked list exported to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")
    
    def clear_all_blocks(self):
        """Clear all blocked websites"""
        if not self.blocked_websites:
            messagebox.showinfo("Info", "No websites are currently blocked")
            return
        
        if messagebox.askyesno("Confirm", 
                             f"Are you sure you want to unblock all {len(self.blocked_websites)} websites?"):
            try:
                hosts_path = self.get_hosts_path()
                # Read and filter out blocked entries
                with open(hosts_path, 'r') as file:
                    lines = file.readlines()
                
                with open(hosts_path, 'w') as file:
                    for line in lines:
                        if not any(website in line for website in self.blocked_websites):
                            file.write(line)
                
                self.blocked_websites.clear()
                self.save_blocked_websites()
                self.update_blocked_list()
                messagebox.showinfo("Success", "All websites have been unblocked")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear blocks: {str(e)}")

def main():
    root = tk.Tk()
    
    # Configure text tags for coloring
    root.option_add('*Text*background', 'white')
    root.option_add('*Text*foreground', 'black')
    
    app = AdvancedWebsiteBlocker(root)
    
    # Configure text tags for results
    app.results_text.tag_configure("safe", foreground="green", font=('Consolas', 9, 'bold'))
    app.results_text.tag_configure("unsafe", foreground="red", font=('Consolas', 9, 'bold'))
    app.results_text.tag_configure("warning", foreground="orange", font=('Consolas', 9))
    app.results_text.tag_configure("error", foreground="red", font=('Consolas', 9))
    
    app.bulk_results.tag_configure("safe", foreground="green", font=('Consolas', 9, 'bold'))
    app.bulk_results.tag_configure("unsafe", foreground="red", font=('Consolas', 9, 'bold'))
    app.bulk_results.tag_configure("error", foreground="red", font=('Consolas', 9))
    
    root.mainloop()

if __name__ == "__main__":
    main()