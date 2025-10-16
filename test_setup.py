#!/usr/bin/env python3
"""
Demo script to test the Snowflake LLM Demo setup
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all required packages can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
        
        import pandas as pd
        print("✅ Pandas imported successfully")
        
        import numpy as np
        print("✅ NumPy imported successfully")
        
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
        
        from data_context import DataContext
        print("✅ DataContext imported successfully")
        
        from llm_orchestrator import LLMOrchestrator
        print("✅ LLMOrchestrator imported successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_data_generation():
    """Test mock data generation"""
    print("\n📊 Testing data generation...")
    
    try:
        from data_context import DataContext
        data_context = DataContext()
        datasets = data_context.get_available_datasets()
        print(f"✅ Available datasets: {', '.join(datasets)}")
        
        for dataset_name in datasets:
            info = data_context.get_dataset_info(dataset_name)
            if "error" not in info:
                print(f"✅ {dataset_name}: {info['record_count']} records, {info['column_count']} columns")
            else:
                print(f"❌ {dataset_name}: {info['error']}")
        
        return True
    except Exception as e:
        print(f"❌ Data generation error: {e}")
        return False

def test_environment():
    """Test environment configuration"""
    print("\n⚙️ Testing environment...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_example.exists():
        print("✅ .env.example file found")
    else:
        print("❌ .env.example file missing")
    
    if env_file.exists():
        print("✅ .env file found")
        
        # Check for API key placeholders
        with open(env_file, 'r') as f:
            content = f.read()
            
        if "your_openai_api_key_here" in content:
            print("⚠️  OpenAI API key needs to be configured")
        elif "OPENAI_API_KEY=" in content:
            print("✅ OpenAI API key configured")
            
        if "your_anthropic_api_key_here" in content:
            print("⚠️  Anthropic API key needs to be configured")
        elif "ANTHROPIC_API_KEY=" in content:
            print("✅ Anthropic API key configured")
            
        if "your_google_api_key_here" in content:
            print("⚠️  Google API key needs to be configured")
        elif "GOOGLE_API_KEY=" in content:
            print("✅ Google API key configured")
    else:
        print("⚠️  .env file not found - copy from .env.example and configure API keys")
    
    return True

def main():
    """Run all tests"""
    print("🚀 Snowflake LLM Demo - Setup Test\n")
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    tests = [
        test_imports,
        test_data_generation,
        test_environment
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"❌ Test failed: {e}")
            results.append(False)
    
    print("\n" + "="*50)
    if all(results):
        print("🎉 All tests passed! You can run the application with:")
        print("   streamlit run main.py")
        print("   or")
        print("   ./run.sh")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nTo fix issues:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Copy .env.example to .env and add your API keys")
        print("3. Run this test again: python test_setup.py")
    
    print("="*50)

if __name__ == "__main__":
    main()
