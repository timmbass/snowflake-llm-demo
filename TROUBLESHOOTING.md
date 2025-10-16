# 🔧 Troubleshooting Guide

## API Key Issues

### OpenAI Quota Exceeded (Error 429)
**Problem**: "You exceeded your current quota, please check your plan and billing details"

**Solutions**:
1. **Check your billing**: Visit [OpenAI Billing](https://platform.openai.com/account/billing)
2. **Add payment method**: Ensure you have a valid payment method on file
3. **Upgrade plan**: Consider upgrading to a paid plan if on free tier
4. **Wait for reset**: Free tier quotas reset monthly
5. **Use alternative provider**: Switch to Anthropic or Google in the sidebar

### API Key Format Issues
**Problem**: Authentication errors or "API key not found"

**Solutions**:
1. **Check .env format**: Remove quotes around API keys
   ```bash
   # ❌ Wrong
   OPENAI_API_KEY='sk-proj-...'
   
   # ✅ Correct  
   OPENAI_API_KEY=sk-proj-...
   ```
2. **Restart application**: Changes to .env require restart
3. **Verify key validity**: Test key at [OpenAI Playground](https://platform.openai.com/playground)

## Demo Mode

When API keys are unavailable or quota exceeded, the app automatically switches to **Demo Mode**:
- ✅ All features remain functional
- ✅ Realistic sample responses provided
- ✅ Data exploration works with mock datasets
- ✅ Interface fully interactive

## Getting API Keys

### OpenAI
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create account or sign in
3. Click "Create new secret key"
4. Copy key to `.env` file

### Anthropic Claude
1. Visit [Anthropic Console](https://console.anthropic.com/)
2. Create account or sign in
3. Go to "API Keys" section
4. Generate new key
5. Copy key to `.env` file

### Google Gemini
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with Google account
3. Click "Create API Key"
4. Copy key to `.env` file

## Common Solutions

### App Won't Start
```bash
# Check Python environment
/Users/timothybass/snowflake_demo/.venv/bin/python --version

# Reinstall dependencies
pip install -r requirements.txt

# Test setup
python test_setup.py
```

### Port Already in Use
```bash
# Use different port
streamlit run main.py --server.port 8502
```

### Import Errors
```bash
# Activate virtual environment
source .venv/bin/activate

# Install missing packages
pip install streamlit pandas numpy python-dotenv
```

## Support Resources

- **Streamlit Docs**: https://docs.streamlit.io/
- **OpenAI Docs**: https://platform.openai.com/docs/
- **Anthropic Docs**: https://docs.anthropic.com/
- **Google AI Docs**: https://ai.google.dev/

## Quick Fixes

| Problem | Solution |
|---------|----------|
| Quota exceeded | Switch provider or use demo mode |
| Key not working | Check format, restart app |
| Import errors | Reinstall dependencies |
| App won't load | Check port, restart application |
| Demo mode stuck | Verify API keys in .env file |
