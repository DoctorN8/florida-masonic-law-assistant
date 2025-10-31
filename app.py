"""
app.py - Entry point for Hugging Face Spaces deployment
This file is required by Hugging Face Spaces to launch the Gradio interface
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Import and launch the interface
from src.main import create_interface

# Create and launch the demo
demo = create_interface()

# Launch with Hugging Face Spaces configuration
if __name__ == "__main__":
    demo.launch(
        share=False,  # HF Spaces provides its own URL
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True
    )
