#!/usr/bin/env python3
"""
Pre-deployment verification script
Run this before uploading to GitHub/Replit to catch issues early
"""

import sys
import os
from pathlib import Path

def check_file_exists(filepath, critical=True):
    """Check if a file exists"""
    exists = Path(filepath).exists()
    status = "✅" if exists else ("❌" if critical else "⚠️")
    print(f"{status} {filepath}")
    return exists

def check_imports():
    """Verify all required modules can be imported"""
    print("\n📦 Checking Python Imports...")
    
    required_modules = [
        "telegram",
        "groq",
        "sqlalchemy",
        "apscheduler",
        "dotenv",
        "pytz",
        "dateparser"
    ]
    
    all_ok = True
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - NOT INSTALLED")
            all_ok = False
    
    return all_ok

def main():
    print("🔍 Pre-Deployment Verification\n")
    print("=" * 50)
    
    # Check configuration files
    print("\n📄 Checking Configuration Files...")
    config_ok = all([
        check_file_exists(".replit"),
        check_file_exists("replit.nix"),
        check_file_exists(".gitignore"),
        check_file_exists("requirements.txt"),
        check_file_exists(".env.example"),
    ])
    
    # Check source files
    print("\n🐍 Checking Source Files...")
    source_ok = all([
        check_file_exists("bot/main.py"),
        check_file_exists("bot/handlers.py"),
        check_file_exists("bot/ai_integration.py"),
        check_file_exists("database/db_manager.py"),
        check_file_exists("utils/config.py"),
    ])
    
    # Check documentation
    print("\n📚 Checking Documentation...")
    docs_ok = all([
        check_file_exists("README.md"),
        check_file_exists("REPLIT_DEPLOYMENT.md"),
        check_file_exists("GITHUB_UPLOAD_CHECKLIST.md"),
    ])
    
    # Check that .env is NOT present (should use .env.example)
    print("\n🔒 Checking Security...")
    env_file = Path(".env")
    if env_file.exists():
        print("⚠️  .env file found - This should NOT be committed!")
        print("   Make sure .env is in .gitignore")
    else:
        print("✅ No .env file (good - use .env.example as template)")
    
    # Check imports
    imports_ok = check_imports()
    
    # Summary
    print("\n" + "=" * 50)
    print("\n📊 SUMMARY:")
    print(f"  Configuration Files: {'✅ PASS' if config_ok else '❌ FAIL'}")
    print(f"  Source Files:       {'✅ PASS' if source_ok else '❌ FAIL'}")
    print(f"  Documentation:      {'✅ PASS' if docs_ok else '❌ FAIL'}")
    print(f"  Python Imports:     {'✅ PASS' if imports_ok else '❌ FAIL'}")
    
    if all([config_ok, source_ok, docs_ok, imports_ok]):
        print("\n🎉 ALL CHECKS PASSED!")
        print("✅ Ready to upload to GitHub and deploy to Replit")
        print("\nNext steps:")
        print("1. Read GITHUB_UPLOAD_CHECKLIST.md")
        print("2. Push to GitHub")
        print("3. Import to Replit")
        print("4. Configure Secrets in Replit")
        print("5. Click Run!")
        return 0
    else:
        print("\n⚠️  SOME CHECKS FAILED")
        print("Fix the issues above before deploying")
        return 1

if __name__ == "__main__":
    sys.exit(main())
