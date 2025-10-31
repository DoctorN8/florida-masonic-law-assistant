#!/usr/bin/env python3
"""
Test script to verify the Florida Masonic Law Assistant setup
"""

import sys
from pathlib import Path

def test_imports():
    """Test that all required packages are installed"""
    print("Testing imports...")

    try:
        import numpy
        print("✓ numpy")
    except ImportError:
        print("✗ numpy - Run: pip install numpy")
        return False

    try:
        import faiss
        print("✓ faiss")
    except ImportError:
        print("✗ faiss - Run: pip install faiss-cpu")
        return False

    try:
        from sentence_transformers import SentenceTransformer
        print("✓ sentence-transformers")
    except ImportError:
        print("✗ sentence-transformers - Run: pip install sentence-transformers")
        return False

    try:
        import groq
        print("✓ groq")
    except ImportError:
        print("✗ groq - Run: pip install groq")
        return False

    try:
        import ollama
        print("✓ ollama")
    except ImportError:
        print("⚠ ollama - Optional (Run: pip install ollama)")

    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv")
    except ImportError:
        print("✗ python-dotenv - Run: pip install python-dotenv")
        return False

    return True
    
    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv")
    except ImportError:
        print("✗ python-dotenv - Run: pip install python-dotenv")
        return False
    
    return True

def test_data_files():
    """Test that required data files exist"""
    print("\nTesting data files...")

    base_path = Path(__file__).parent
    data_path = base_path / "data" / "processing_metadata.json"

    if data_path.exists():
        print(f"✓ Found data file: {data_path}")
        return True
    else:
        print(f"✗ Data file not found: {data_path}")
        print("  Please ensure processing_metadata.json is in the data/ directory")
        return False

def test_env_config():
    """Test environment configuration"""
    print("\nTesting environment configuration...")

    import os
    from dotenv import load_dotenv

    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq")

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        print(f"✓ LLM_PROVIDER set to: {provider}")
        if api_key and api_key != "your_groq_api_key_here":
            print("✓ GROQ_API_KEY is configured")
            return True
        else:
            print("✗ GROQ_API_KEY not configured")
            print("  Get free API key at: https://console.groq.com")
            print("  Create a .env file with: GROQ_API_KEY=your_key_here")
            return False

    elif provider == "ollama":
        print(f"✓ LLM_PROVIDER set to: {provider}")
        try:
            import ollama  # type: ignore
            # Attempt a simple call to verify Ollama is running
            ollama.list()
            print("✓ Ollama is running")
            return True
        except Exception:
            print("✗ Ollama is not running or not reachable")
            print("  Start Ollama with: ollama serve")
            return False

    else:
        print(f"✗ Unknown LLM_PROVIDER: {provider}")
        print("  Valid options: groq, ollama")
        return False
    
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if api_key and api_key != "your_openai_api_key_here":
        print("✓ OPENAI_API_KEY is configured")
        return True
    else:
        print("✗ OPENAI_API_KEY not configured")
        print("  Create a .env file with your OpenAI API key")
        print("  See .env.example for template")
        return False

def test_modules():
    """Test that custom modules can be imported"""
    print("\nTesting custom modules...")
    
    sys.path.append(str(Path(__file__).parent / "src"))
    
    try:
        from src.data_loader import DataLoader
        print("✓ data_loader")
    except Exception as e:
        print(f"✗ data_loader - {e}")
        return False
    
    try:
        from src.embedding_indexer import EmbeddingIndexer
        print("✓ embedding_indexer")
    except Exception as e:
        print(f"✗ embedding_indexer - {e}")
        return False
    
    try:
        from src.llm_generator import LLMResponseGenerator
        print("✓ llm_generator")
    except Exception as e:
        print(f"✗ llm_generator - {e}")
        return False
    
    try:
        from src.search import SearchEngine
        print("✓ search")
    except Exception as e:
        print(f"✗ search - {e}")
        return False
    
    return True

def main():
    print("=" * 80)
    print("Florida Masonic Law Assistant - Setup Test")
    print("=" * 80)
    print()
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Data Files", test_data_files()))
    results.append(("Environment Config", test_env_config()))
    results.append(("Custom Modules", test_modules()))
    
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    all_passed = True
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{test_name:.<50} {status}")
        if not passed:
            all_passed = False
    
    print("=" * 80)
    
    if all_passed:
        print("\n✓ All tests passed! You're ready to use the assistant.")
        print("\nRun: python query.py")
        return 0
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
