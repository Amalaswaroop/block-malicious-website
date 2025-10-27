import tkinter as tk
from tkinter import ttk
from config import PROJECT_INFO

class ProjectInfoWindow:
    def __init__(self, parent):
        self.parent = parent
        self.create_window()
    
    def create_window(self):
        """Create project information window"""
        self.window = tk.Toplevel(self.parent)
        self.window.title("Project Information - Advanced Website Blocker")
        self.window.geometry("850x700")
        self.window.configure(bg='#2C3E50')
        self.window.resizable(True, True)
        
        # Create main frame with scrollbar
        main_frame = tk.Frame(self.window, bg='#2C3E50')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create canvas and scrollbar
        canvas = tk.Canvas(main_frame, bg='#2C3E50', highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#2C3E50')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Project Header
        header_frame = tk.Frame(scrollable_frame, bg='#34495E', relief='raised', bd=2)
        header_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(header_frame, text=PROJECT_INFO['name'], 
                font=('Arial', 20, 'bold'), fg='white', bg='#34495E').pack(pady=15)
        
        tk.Label(header_frame, text=PROJECT_INFO['description'], 
                font=('Arial', 12), fg='#BDC3C7', bg='#34495E', wraplength=800).pack(pady=(0, 15))
        
        # Project Details Section
        self.create_section(scrollable_frame, "Project Details", self.create_project_details)
        
        # Development Team Section
        self.create_section(scrollable_frame, "Development Team", self.create_team_section)
        
        # Features Section
        self.create_section(scrollable_frame, "Application Features", self.create_features_section)
        
        # Company Information
        self.create_section(scrollable_frame, "Company Information", self.create_company_section)
        
        # Close Button
        close_btn = tk.Button(scrollable_frame, text="Close Window", 
                             command=self.window.destroy,
                             bg='#E74C3C', fg='white',
                             font=('Arial', 12, 'bold'), padx=30, pady=10)
        close_btn.pack(pady=20)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mouse wheel to scroll
        canvas.bind("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
    
    def create_section(self, parent, title, content_creator):
        """Create a consistent section with title and content"""
        section_frame = tk.Frame(parent, bg='#2C3E50')
        section_frame.pack(fill='x', pady=10)
        
        # Section title
        title_label = tk.Label(section_frame, text=title, 
                              font=('Arial', 14, 'bold'), fg='#3498DB', bg='#2C3E50')
        title_label.pack(anchor='w', pady=(0, 10))
        
        # Section content
        content_frame = tk.Frame(section_frame, bg='#34495E', relief='sunken', bd=1)
        content_frame.pack(fill='x', padx=5)
        
        content_creator(content_frame)
    
    def create_project_details(self, parent):
        """Create project details content"""
        details = [
            ("Project Name", PROJECT_INFO['name']),
            ("Description", PROJECT_INFO['description']),
            ("Start Date", PROJECT_INFO['start_date']),
            ("End Date", PROJECT_INFO['end_date']),
            ("Status", PROJECT_INFO['status']),
            ("Project Type", "Cyber Security Internship Project")
        ]
        
        for i, (label, value) in enumerate(details):
            row_frame = tk.Frame(parent, bg='#34495E')
            row_frame.pack(fill='x', padx=10, pady=5)
            
            tk.Label(row_frame, text=label + ":", font=('Arial', 10, 'bold'),
                    fg='#3498DB', bg='#34495E', width=15, anchor='w').pack(side='left')
            tk.Label(row_frame, text=value, font=('Arial', 10),
                    fg='white', bg='#34495E', anchor='w').pack(side='left', padx=(10, 0))
    
    def create_team_section(self, parent):
        """Create development team section"""
        # Header row
        header_frame = tk.Frame(parent, bg='#2C3E50')
        header_frame.pack(fill='x', padx=10, pady=(10, 5))
        
        headers = ["Developer Name", "Employee ID", "Email Address"]
        widths = [25, 15, 35]
        
        for i, (header, width) in enumerate(zip(headers, widths)):
            tk.Label(header_frame, text=header, font=('Arial', 10, 'bold'),
                    fg='#3498DB', bg='#2C3E50', width=width).grid(row=0, column=i, padx=2)
        
        # Developer rows
        for dev in PROJECT_INFO['developers']:
            dev_frame = tk.Frame(parent, bg='#2C3E50')
            dev_frame.pack(fill='x', padx=10, pady=2)
            
            tk.Label(dev_frame, text=dev['name'], font=('Arial', 9),
                    fg='white', bg='#2C3E50', width=25, anchor='w').grid(row=0, column=0, padx=2)
            tk.Label(dev_frame, text=dev['emp_id'], font=('Arial', 9),
                    fg='white', bg='#2C3E50', width=15, anchor='w').grid(row=0, column=1, padx=2)
            tk.Label(dev_frame, text=dev['email'], font=('Arial', 9),
                    fg='white', bg='#2C3E50', width=35, anchor='w').grid(row=0, column=2, padx=2)
    
    def create_features_section(self, parent):
        """Create features list"""
        features = [
            "🔒 Real-time Multi-API Website Security Scanning",
            "🛡️ VirusTotal, Google Safe Browsing, URLScan Integration",
            "📊 Bulk Website Upload and Processing",
            "🚫 Automatic Hosts File Modification",
            "📧 Automated Email Notifications",
            "🔐 Random Secure Password Generator",
            "📋 Project Information & Documentation",
            "🎨 User-Friendly Graphical Interface",
            "💻 Cross-Platform Compatibility",
            "📈 Comprehensive Security Reports",
            "⚡ Fast & Efficient Scanning",
            "🔍 Multiple Malicious Website Detection Methods"
        ]
        
        for feature in features:
            feature_frame = tk.Frame(parent, bg='#34495E')
            feature_frame.pack(fill='x', padx=15, pady=3)
            
            tk.Label(feature_frame, text=feature, font=('Arial', 10),
                    fg='white', bg='#34495E', anchor='w').pack(fill='x')
    
    def create_company_section(self, parent):
        """Create company information"""
        company_frame = tk.Frame(parent, bg='#34495E')
        company_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(company_frame, text="Supraja Technologies", 
                font=('Arial', 12, 'bold'), fg='#3498DB', bg='#34495E').pack(anchor='w')
        
        tk.Label(company_frame, text="Cyber Security Solutions & Innovation", 
                font=('Arial', 10), fg='#BDC3C7', bg='#34495E').pack(anchor='w', pady=(0, 5))
        
        contact_frame = tk.Frame(company_frame, bg='#34495E')
        contact_frame.pack(fill='x', pady=5)
        
        tk.Label(contact_frame, text="Email:", font=('Arial', 9, 'bold'),
                fg='#3498DB', bg='#34495E', width=8, anchor='w').pack(side='left')
        tk.Label(contact_frame, text=PROJECT_INFO['company_email'], font=('Arial', 9),
                fg='white', bg='#34495E').pack(side='left', padx=(5, 0))
        
        tk.Label(company_frame, text="This project was developed as part of a Cyber Security Internship\n"
                "to Secure Organizations from Cyber Frauds performed by Hackers.",
                font=('Arial', 9, 'italic'), fg='#7F8C8D', bg='#34495E',
                justify='left').pack(anchor='w', pady=(10, 0))