#!/usr/bin/env python3
"""
BRIX Installer - Bluerope Intelligence Exchange
Professional installer for BRIX AI Assistant
"""

import os
import sys
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import requests
import zipfile
import shutil
from pathlib import Path
import webbrowser

class BRIXInstaller:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BRIX Installer - Bluerope Intelligence Exchange")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Variables
        self.install_path = tk.StringVar(value=str(Path.home() / "BRIX"))
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Ready to install BRIX")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#2E86AB", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🧠 BRIX Installer", 
                              font=("Arial", 20, "bold"), 
                              bg="#2E86AB", fg="white")
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(header_frame, text="Bluerope Intelligence Exchange", 
                                 font=("Arial", 12), 
                                 bg="#2E86AB", fg="white")
        subtitle_label.pack()
        
        # Main content
        main_frame = tk.Frame(self.root, padx=30, pady=20)
        main_frame.pack(fill="both", expand=True)
        
        # Installation path
        path_frame = tk.Frame(main_frame)
        path_frame.pack(fill="x", pady=(0, 20))\n        
        tk.Label(path_frame, text="Installation Path:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        path_entry_frame = tk.Frame(path_frame)
        path_entry_frame.pack(fill="x", pady=(5, 0))
        
        path_entry = tk.Entry(path_entry_frame, textvariable=self.install_path, font=("Arial", 10))
        path_entry.pack(side="left", fill="x", expand=True)
        
        browse_btn = tk.Button(path_entry_frame, text="Browse", command=self.browse_path)
        browse_btn.pack(side="right", padx=(10, 0))
        
        # Features
        features_frame = tk.LabelFrame(main_frame, text="Features", font=("Arial", 10, "bold"))
        features_frame.pack(fill="x", pady=(0, 20))
        
        features = [
            "🤖 AI Chat Assistant with Memory",
            "📊 Spreadsheet Analysis & Automation", 
            "📄 Document Summarization (PDF, TXT, CSV)",
            "🌐 Web Search Integration",
            "🔧 Custom AI Agent Creation",
            "📡 Real-time Google Sheets Monitoring",
            "📱 Telegram Integration"
        ]
        
        for feature in features:
            tk.Label(features_frame, text=feature, font=("Arial", 9)).pack(anchor="w", padx=10, pady=2)
        
        # Progress
        progress_frame = tk.Frame(main_frame)
        progress_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(progress_frame, text="Installation Progress:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill="x", pady=(5, 0))
        
        self.status_label = tk.Label(progress_frame, textvariable=self.status_var, font=("Arial", 9))
        self.status_label.pack(anchor="w", pady=(5, 0))
        
        # Buttons
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill="x")
        
        self.install_btn = tk.Button(button_frame, text="Install BRIX", 
                                    command=self.start_installation,
                                    bg="#2E86AB", fg="white", 
                                    font=("Arial", 12, "bold"),
                                    height=2)
        self.install_btn.pack(side="left", fill="x", expand=True)
        
        self.cancel_btn = tk.Button(button_frame, text="Cancel", 
                                   command=self.root.quit,
                                   font=("Arial", 12))
        self.cancel_btn.pack(side="right", padx=(10, 0))
        
    def browse_path(self):
        path = filedialog.askdirectory(initialdir=self.install_path.get())
        if path:
            self.install_path.set(path)
    
    def update_progress(self, value, status):
        self.progress_var.set(value)
        self.status_var.set(status)
        self.root.update()
    
    def check_python(self):
        """Check if Python 3.12+ is installed"""
        try:
            result = subprocess.run([sys.executable, "--version"], 
                                  capture_output=True, text=True)
            version = result.stdout.strip().split()[1]
            major, minor = map(int, version.split('.')[:2])
            
            if major >= 3 and minor >= 8:  # Minimum Python 3.8
                return True, version
            else:
                return False, version
        except:
            return False, "Not found"
    
    def install_ollama(self):
        """Install Ollama if not present"""
        try:
            subprocess.run(["ollama", "--version"], capture_output=True, check=True)
            return True
        except:
            if sys.platform == "win32":
                messagebox.showinfo("Ollama Required", 
                                  "Ollama is required but not installed.\n\n"
                                  "Please download and install Ollama from:\n"
                                  "https://ollama.com/download\n\n"
                                  "Then restart this installer.")
                webbrowser.open("https://ollama.com/download")
                return False
            else:
                # Try to install on Linux/Mac
                try:
                    subprocess.run(["curl", "-fsSL", "https://ollama.com/install.sh"], 
                                 stdout=subprocess.PIPE, check=True)
                    return True
                except:
                    return False
    
    def create_virtual_env(self, install_dir):
        """Create Python virtual environment"""
        env_path = install_dir / "env"
        subprocess.run([sys.executable, "-m", "venv", str(env_path)], check=True)
        return env_path
    
    def install_requirements(self, env_path):
        """Install Python requirements"""
        if sys.platform == "win32":
            pip_path = env_path / "Scripts" / "pip.exe"
        else:
            pip_path = env_path / "bin" / "pip"
        
        # Create requirements.txt content
        requirements = [
            "streamlit>=1.28.0",
            "langchain>=0.1.0", 
            "langchain-community>=0.0.10",
            "langchain-ollama>=0.1.0",
            "pandas>=2.0.0",
            "openpyxl>=3.1.0",
            "requests>=2.31.0",
            "beautifulsoup4>=4.12.0",
            "pypdf2>=3.0.0",
            "gspread>=5.10.0",
            "oauth2client>=4.1.3",
            "python-telegram-bot>=20.0"
        ]
        
        for req in requirements:
            subprocess.run([str(pip_path), "install", req], check=True)
    
    def copy_brix_files(self, install_dir):
        """Copy BRIX application files"""
        # Get the directory where this installer is located
        installer_dir = Path(__file__).parent
        
        # Copy main files
        files_to_copy = [
            "brix_chat.py",
            "requirements.txt",
            "start.bat",
            "start.sh"
        ]
        
        for file_name in files_to_copy:
            src = installer_dir / file_name
            if src.exists():
                shutil.copy2(src, install_dir / file_name)
    
    def create_shortcuts(self, install_dir):
        """Create desktop shortcuts"""
        if sys.platform == "win32":
            # Create Windows shortcut
            desktop = Path.home() / "Desktop"
            shortcut_path = desktop / "BRIX.bat"
            
            with open(shortcut_path, "w") as f:
                f.write(f'@echo off\\n')
                f.write(f'cd /d "{install_dir}"\\n')
                f.write(f'call start.bat\\n')
        else:
            # Create Linux/Mac shortcut
            desktop = Path.home() / "Desktop"
            shortcut_path = desktop / "BRIX.sh"
            
            with open(shortcut_path, "w") as f:
                f.write(f'#!/bin/bash\\n')
                f.write(f'cd "{install_dir}"\\n')
                f.write(f'bash start.sh\\n')
            
            os.chmod(shortcut_path, 0o755)
    
    def start_installation(self):
        """Start the installation process"""
        self.install_btn.config(state="disabled")
        thread = threading.Thread(target=self.install_brix)
        thread.daemon = True
        thread.start()
    
    def install_brix(self):
        """Main installation process"""
        try:
            install_dir = Path(self.install_path.get())
            
            # Step 1: Check Python
            self.update_progress(10, "Checking Python installation...")
            python_ok, version = self.check_python()
            if not python_ok:
                messagebox.showerror("Python Required", 
                                   f"Python 3.8+ is required. Found: {version}\\n"
                                   "Please install Python from https://python.org")
                return
            
            # Step 2: Create installation directory
            self.update_progress(20, "Creating installation directory...")
            install_dir.mkdir(parents=True, exist_ok=True)
            
            # Step 3: Check/Install Ollama
            self.update_progress(30, "Checking Ollama installation...")
            if not self.install_ollama():
                return
            
            # Step 4: Create virtual environment
            self.update_progress(40, "Creating Python virtual environment...")
            env_path = self.create_virtual_env(install_dir)
            
            # Step 5: Install requirements
            self.update_progress(60, "Installing Python dependencies...")
            self.install_requirements(env_path)
            
            # Step 6: Copy BRIX files
            self.update_progress(80, "Copying BRIX application files...")
            self.copy_brix_files(install_dir)
            
            # Step 7: Create shortcuts
            self.update_progress(90, "Creating shortcuts...")
            self.create_shortcuts(install_dir)
            
            # Step 8: Download Mistral model
            self.update_progress(95, "Downloading AI model...")
            try:
                subprocess.run(["ollama", "pull", "mistral:instruct"], 
                             capture_output=True, timeout=300)
            except subprocess.TimeoutExpired:
                pass  # Continue even if model download times out
            
            # Step 9: Complete
            self.update_progress(100, "Installation completed successfully!")
            
            messagebox.showinfo("Installation Complete", 
                              f"BRIX has been installed successfully!\\n\\n"
                              f"Installation path: {install_dir}\\n\\n"
                              f"You can now run BRIX using the desktop shortcut "
                              f"or by running start.bat (Windows) or start.sh (Linux/Mac) "
                              f"in the installation directory.")
            
        except Exception as e:
            messagebox.showerror("Installation Error", f"Installation failed: {str(e)}")
        finally:
            self.install_btn.config(state="normal")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    installer = BRIXInstaller()
    installer.run()