#!/bin/bash

# Snowflake LLM Demo Launcher Script

echo "🚀 Starting Snowflake LLM Demo..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run: python -m venv .venv"
    exit 1
fi

# Activate virtual environment and run the app
source .venv/bin/activate

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Copying from .env.example..."
    cp .env.example .env
    echo "📝 Please edit .env file and add your API keys"
fi

# Install dependencies if needed
echo "📦 Checking dependencies..."
pip install -q -r requirements.txt

# Run the Streamlit app
echo "🌟 Launching Streamlit app..."
echo "🌐 Open http://localhost:8501 in your browser"
streamlit run main.py
