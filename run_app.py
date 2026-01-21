#!/usr/bin/env python3
"""
ICU Patient Management System - Runner Script
Starts both CLI and Web interfaces with proper configuration
"""

import subprocess
import sys
import os
import time
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.resolve()

def run_cli():
    """Run the CLI interface"""
    print("\n" + "="*60)
    print("🖥️  Starting CLI Interface...")
    print("="*60 + "\n")
    
    env = os.environ.copy()
    env['ICU_ENVIRONMENT'] = os.getenv('ICU_ENVIRONMENT', 'development')
    
    try:
        subprocess.run(
            [sys.executable, str(PROJECT_ROOT / 'cli_improved.py')],
            env=env,
            cwd=str(PROJECT_ROOT)
        )
    except KeyboardInterrupt:
        print("\n✓ CLI stopped by user")
    except Exception as e:
        print(f"\n✗ Error running CLI: {e}")


def run_web(port=5000):
    """Run the Web interface"""
    print("\n" + "="*60)
    print(f"🌐 Starting Web Interface on port {port}...")
    print("="*60 + "\n")
    
    env = os.environ.copy()
    env['ICU_WEB_PORT'] = str(port)
    env['ICU_ENVIRONMENT'] = os.getenv('ICU_ENVIRONMENT', 'development')
    
    try:
        subprocess.run(
            [sys.executable, str(PROJECT_ROOT / 'app.py')],
            env=env,
            cwd=str(PROJECT_ROOT)
        )
    except KeyboardInterrupt:
        print(f"\n✓ Web server (port {port}) stopped by user")
    except Exception as e:
        print(f"\n✗ Error running Web: {e}")


def show_menu():
    """Display the runner menu"""
    print("\n" + "="*60)
    print("ICU Patient Management System - Execution Menu")
    print("="*60)
    print("[1] Run CLI Interface Only")
    print("[2] Run Web Interface Only")
    print("[3] Run Both (CLI + Web on different terminals)")
    print("[4] Run Both (Sequential)")
    print("[5] Run Web on Custom Port")
    print("[6] Exit")
    print("="*60)


def main():
    """Main runner menu"""
    while True:
        show_menu()
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            run_cli()
        
        elif choice == "2":
            run_web()
        
        elif choice == "3":
            print("\nThis option requires running commands in separate terminals!")
            print("\nCopy and paste these commands in separate terminal windows:\n")
            
            port = input("Enter port for Web interface (default: 5000): ").strip() or "5000"
            
            print(f"\n[Terminal 1]")
            print("python cli_improved.py\n")
            
            print(f"[Terminal 2]")
            print(f"set ICU_WEB_PORT={port}")
            print(f"python app.py\n")
            
            print("Or use the provided shell/batch scripts:")
            print(f"  Windows: run_both.bat")
            print(f"  Linux/Mac: ./run_both.sh")
        
        elif choice == "4":
            port = input("Enter port for Web interface (default: 5000): ").strip() or "5000"
            
            print("\n⏳ Starting CLI first (press Ctrl+C to stop and start Web)...")
            try:
                run_cli()
            except KeyboardInterrupt:
                pass
            
            print("\n⏳ Now starting Web interface...")
            run_web(int(port))
        
        elif choice == "5":
            port = input("Enter port for Web interface: ").strip()
            
            if not port.isdigit():
                print("Invalid port number!")
                continue
            
            run_web(int(port))
        
        elif choice == "6":
            print("\n✓ Goodbye! 👋")
            break
        
        else:
            print("\nInvalid option! Please try again.")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Application stopped by user")
        sys.exit(0)
