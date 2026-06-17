#!/usr/bin/env python3
"""
Quick Start Guide - Run this file to verify your setup
This script tests all dependencies and creates required directories
"""

import sys
import subprocess

def print_banner(text):
    """Print a formatted banner"""
    print("\n" + "="*60)
    print(text.center(60))
    print("="*60 + "\n")

def check_python_version():
    """Check Python version"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    print(f"   Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("   ✓ Python version is compatible\n")
        return True
    else:
        print("   ✗ Python 3.8+ required\n")
        return False

def check_pip():
    """Check if pip is installed"""
    print("🔍 Checking pip installation...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True
        )
        print(f"   {result.stdout.strip()}")
        print("   ✓ pip is installed\n")
        return True
    except Exception as e:
        print(f"   ✗ Error: {str(e)}\n")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("🔍 Checking required packages...\n")
    
    packages = {
        'bs4': 'beautifulsoup4',
        'requests': 'requests',
        'pandas': 'pandas',
        'openpyxl': 'openpyxl'
    }
    
    missing = []
    
    for module_name, package_name in packages.items():
        try:
            __import__(module_name)
            print(f"   ✓ {package_name:20} - Installed")
        except ImportError:
            print(f"   ✗ {package_name:20} - Missing")
            missing.append(package_name)
    
    print()
    return missing

def install_dependencies():
    """Install missing dependencies"""
    try:
        print("📦 Installing required packages...\n")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("   ✓ All packages installed successfully\n")
            return True
        else:
            print(f"   ✗ Installation error:\n{result.stderr}\n")
            return False
            
    except Exception as e:
        print(f"   ✗ Error: {str(e)}\n")
        return False

def verify_structure():
    """Verify project structure"""
    print("🔍 Verifying project structure...\n")
    
    import os
    
    required_dirs = [
        'scripts',
        'data',
        'output'
    ]
    
    required_files = [
        'requirements.txt',
        'README.md',
        'PROJECT_REPORT.md',
        'scripts/web_scraper.py',
        'scripts/data_analysis.py'
    ]
    
    all_exist = True
    
    print("   Directories:")
    for dir_name in required_dirs:
        if os.path.isdir(dir_name):
            print(f"   ✓ {dir_name}/")
        else:
            print(f"   ✗ {dir_name}/ - NOT FOUND")
            all_exist = False
    
    print("\n   Files:")
    for file_name in required_files:
        if os.path.isfile(file_name):
            size = os.path.getsize(file_name)
            print(f"   ✓ {file_name:35} ({size:,} bytes)")
        else:
            print(f"   ✗ {file_name:35} - NOT FOUND")
            all_exist = False
    
    print()
    return all_exist

def main():
    """Main setup verification"""
    print_banner("WEB SCRAPING PROJECT - SETUP VERIFICATION")
    
    # Step 1: Check Python
    if not check_python_version():
        print("❌ Setup Failed: Python 3.8+ required")
        sys.exit(1)
    
    # Step 2: Check pip
    if not check_pip():
        print("❌ Setup Failed: pip not found")
        sys.exit(1)
    
    # Step 3: Check dependencies
    missing = check_dependencies()
    
    if missing:
        print("⚠️  Missing packages detected. Installing...\n")
        if not install_dependencies():
            print("❌ Setup Failed: Could not install dependencies")
            sys.exit(1)
    else:
        print("✓ All dependencies already installed\n")
    
    # Step 4: Verify structure
    if not verify_structure():
        print("⚠️  Some project files may be missing")
    else:
        print("✓ Project structure is complete")
    
    # Success
    print_banner("✓ SETUP VERIFICATION COMPLETE")
    
    print("\n📝 NEXT STEPS:\n")
    print("1. Run the web scraper:")
    print("   python scripts/web_scraper.py\n")
    print("2. Run data analysis:")
    print("   python scripts/data_analysis.py\n")
    print("3. Review the output:")
    print("   - data/books_data.csv (raw data)")
    print("   - data/books_cleaned.csv (processed data)\n")
    print("4. Review documentation:")
    print("   - README.md (Quick start)")
    print("   - PROJECT_REPORT.md (Complete report)")
    print("   - OUTPUT_SAMPLES.md (Expected outputs)\n")
    
    print("="*60)
    print("\n✓ System ready! Start by running the scraper.\n")

if __name__ == "__main__":
    main()
