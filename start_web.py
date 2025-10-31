#!/usr/bin/env python3
"""
Quick Start Script for Florida Masonic Law Digital Assistant
Launches the Gradio web interface
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Check for API key
if not os.getenv("GROQ_API_KEY"):
    print("⚠️  WARNING: GROQ_API_KEY not found in environment variables")
    print("   The application will not work without an API key.")
    print("   Please set GROQ_API_KEY in your .env file or environment.")
    print()
    response = input("Continue anyway? (y/n): ")
    if response.lower() != 'y':
        sys.exit(1)

print("🚀 Starting Florida Masonic Law Digital Assistant...")
print("📍 Web interface will be available at: http://localhost:7860")
print()

# Import and launch
from src.main import create_interface

try:
    demo = create_interface()
    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        quiet=False
    )
except KeyboardInterrupt:
    print("\n\n👋 Shutting down gracefully...")
    sys.exit(0)
except Exception as e:
    print(f"\n❌ Error starting application: {e}")
    print("\nTroubleshooting:")
    print("1. Ensure all dependencies are installed: pip install -r requirements.txt")
    print("2. Check that GROQ_API_KEY is set in .env file")
    print("3. Verify data files exist in data/ directory")
    sys.exit(1)
