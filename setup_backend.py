#!/usr/bin/env python3
"""
Setup script for the FastAPI Resume Analyzer Backend
"""
import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def setup_environment():
    """Set up the environment"""
    print("🚀 Setting up FastAPI Resume Analyzer Backend")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Change to server directory
    if not os.path.exists("server"):
        print("❌ Server directory not found. Please run this script from the project root.")
        return False
    
    os.chdir("server")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        return False
    
    # Create data directory
    if not os.path.exists("data"):
        os.makedirs("data")
        print("✅ Created data directory")
    
    # Check for .env file
    if not os.path.exists(".env"):
        if os.path.exists("env.example"):
            print("⚠️  .env file not found. Please copy env.example to .env and configure your API keys.")
            print("   cp env.example .env")
            print("   Then edit .env and add your GEMINI_API_KEY")
        else:
            print("❌ No .env or env.example file found")
            return False
    else:
        print("✅ .env file found")
    
    print("=" * 60)
    print("🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Configure your .env file with GEMINI_API_KEY")
    print("2. Run: python start_server.py")
    print("3. Test: python test_api.py")
    
    return True

if __name__ == "__main__":
    success = setup_environment()
    sys.exit(0 if success else 1)
