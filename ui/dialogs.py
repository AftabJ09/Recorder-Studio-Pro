"""Dialog windows for settings, metadata, and GitHub"""

import customtkinter as ctk

class SettingsDialog:
    """Settings dialog window"""
    
    def __init__(self, parent, config):
        self.config = config
        
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Settings")
        self.window.geometry("400x300")
        
        # Theme
        theme_frame = ctk.CTkFrame(self.window)
        theme_frame.pack(fill='x', padx=10, pady=5)
        
        ctk.CTkLabel(theme_frame, text="Theme:").pack(side='left')
        theme_var = ctk.StringVar(value=config.get('theme', 'dark'))
        ctk.CTkOptionMenu(
            theme_frame,
            variable=theme_var,
            values=['dark', 'light']
        ).pack(side='left', padx=5)
        
        # Resolution
        res_frame = ctk.CTkFrame(self.window)
        res_frame.pack(fill='x', padx=10, pady=5)
        
        ctk.CTkLabel(res_frame, text="Resolution:").pack(side='left')
        res_var = ctk.StringVar(value=config.get('resolution', '1920x1080'))
        ctk.CTkOptionMenu(
            res_frame,
            variable=res_var,
            values=['1280x720', '1920x1080', '2560x1440', '3840x2160']
        ).pack(side='left', padx=5)
        
        # FPS
        fps_frame = ctk.CTkFrame(self.window)
        fps_frame.pack(fill='x', padx=10, pady=5)
        
        ctk.CTkLabel(fps_frame, text="FPS:").pack(side='left')
        fps_var = ctk.StringVar(value=str(config.get('fps', 30)))
        ctk.CTkOptionMenu(
            fps_frame,
            variable=fps_var,
            values=['24', '30', '60', '120']
        ).pack(side='left', padx=5)
        
        # Save button
        save_btn = ctk.CTkButton(self.window, text="Save", command=self.window.destroy)
        save_btn.pack(pady=20)

class MetadataDialog:
    """Project metadata dialog window"""
    
    def __init__(self, parent, metadata):
        self.metadata = metadata
        
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Project Metadata")
        self.window.geometry("400x400")
        
        # Title
        ctk.CTkLabel(self.window, text="Title:").pack(anchor='w', padx=10, pady=5)
        self.title_entry = ctk.CTkEntry(self.window, width=300)
        self.title_entry.insert(0, metadata.title)
        self.title_entry.pack(padx=10, pady=5)
        
        # Description
        ctk.CTkLabel(self.window, text="Description:").pack(anchor='w', padx=10, pady=5)
        self.desc_entry = ctk.CTkTextbox(self.window, width=300, height=100)
        self.desc_entry.insert('0.0', metadata.description)
        self.desc_entry.pack(padx=10, pady=5)
        
        # Tags
        ctk.CTkLabel(self.window, text="Tags:").pack(anchor='w', padx=10, pady=5)
        self.tags_entry = ctk.CTkEntry(self.window, width=300)
        self.tags_entry.insert(0, ','.join(metadata.tags))
        self.tags_entry.pack(padx=10, pady=5)
        
        # Save button
        save_btn = ctk.CTkButton(self.window, text="Save", command=self.window.destroy)
        save_btn.pack(pady=10)

class GitHubDialog:
    """GitHub configuration dialog window"""
    
    def __init__(self, parent, github_config):
        self.config = github_config
        
        self.window = ctk.CTkToplevel(parent)
        self.window.title("GitHub Settings")
        self.window.geometry("400x300")
        
        # Repository URL
        ctk.CTkLabel(self.window, text="Repository URL:").pack(anchor='w', padx=10, pady=5)
        self.url_entry = ctk.CTkEntry(self.window, width=300)
        self.url_entry.insert(0, github_config.get('repo_url', ''))
        self.url_entry.pack(padx=10, pady=5)
        
        # Username
        ctk.CTkLabel(self.window, text="Username:").pack(anchor='w', padx=10, pady=5)
        self.user_entry = ctk.CTkEntry(self.window, width=300)
        self.user_entry.insert(0, github_config.get('username', ''))
        self.user_entry.pack(padx=10, pady=5)
        
        # Token
        ctk.CTkLabel(self.window, text="Token:").pack(anchor='w', padx=10, pady=5)
        self.token_entry = ctk.CTkEntry(self.window, width=300, show='*')
        self.token_entry.insert(0, github_config.get('token', ''))
        self.token_entry.pack(padx=10, pady=5)
        
        # Save button
        save_btn = ctk.CTkButton(self.window, text="Save", command=self.window.destroy)
        save_btn.pack(pady=10)
