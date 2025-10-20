#!/usr/bin/env python3
"""
Test script to check available Google Gemini models
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def test_google_models():
    """Test Google Gemini API and list available models"""
    try:
        import google.generativeai as genai
        from dotenv import load_dotenv
        
        # Load environment variables from the .env file
        env_path = Path(__file__).parent / '.env'
        load_dotenv(env_path)
        
        api_key = os.getenv("GOOGLE_API_KEY")
        print(f"🔍 API Key found: {'Yes' if api_key else 'No'}")
        print(f"🔍 API Key starts with: {api_key[:10] if api_key else 'None'}...")
        
        if not api_key or api_key == "your_google_api_key_here":
            print("❌ Google API key not configured properly")
            print("💡 Please check your .env file and ensure GOOGLE_API_KEY is set")
            return False
        
        print("🔍 Testing Google Gemini API...")
        
        # Configure the API
        genai.configure(api_key=api_key)
        
        # List available models
        print("\n📋 Available Google Gemini models:")
        models = genai.list_models()
        
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"✅ {model.name} - {model.display_name}")
        
        # Test a simple request with gemini-2.5-flash
        print(f"\n🧪 Testing gemini-2.5-flash model...")
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        response = model.generate_content("Hello, this is a test. Please respond briefly.")
        print(f"✅ Test response: {response.text[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing Google API: {e}")
        return False

def main():
    """Run the Google API test"""
    print("🔍 Google Gemini API Test\n")
    
    if test_google_models():
        print("\n🎉 Google Gemini API is working correctly!")
    else:
        print("\n❌ Google Gemini API test failed.")
        print("\nTroubleshooting:")
        print("1. Check your GOOGLE_API_KEY in .env file")
        print("2. Verify the key is valid at https://aistudio.google.com/app/apikey")
        print("3. Make sure you have access to Gemini models")

if __name__ == "__main__":
    main()
