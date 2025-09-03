#!/usr/bin/env python3
"""
Simple launcher for the Tricount Downloader Streamlit app.
Run this script to start the web interface.
"""

import subprocess
import sys
import os

def main():
    # Change to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print("🚀 Starting Tricount Transaction Downloader...")
    print("📁 Working directory:", script_dir)
    print("🌐 The app will open in your default web browser")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\n👋 Thanks for using Tricount Downloader!")
    except Exception as e:
        print(f"❌ Error starting the app: {e}")
        print("💡 Make sure you have installed the requirements:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()
