<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Snowflake LLM Demo Project Instructions

This is a Python Streamlit application that demonstrates a unified data cloud analysis platform with Generative AI integration.

## Project Architecture

### Components:
1. **Frontend/UI**: Streamlit web interface (`main.py`)
2. **LLM Orchestration**: LangChain and direct LLM SDK integration (`llm_orchestrator.py`)
3. **Data Context**: Mock data simulation with JSON/CSV files (`data_context.py`)
4. **LLM APIs**: Integration with OpenAI, Anthropic, and Google Gemini

### Key Features:
- Interactive Streamlit interface with tabs for different analysis types
- Multi-provider LLM support (OpenAI GPT-4, Anthropic Claude, Google Gemini)
- Mock data context with realistic business datasets (sales, customers, products, market, financial)
- Data analysis, scenario generation, and data exploration capabilities
- Environment-based configuration with `.env` file support

### Code Guidelines:
- Use type hints for all function parameters and return values
- Implement proper error handling for API calls and data operations
- Follow Streamlit best practices for UI components and state management
- Structure LLM prompts clearly with proper templates
- Maintain separation of concerns between UI, orchestration, and data layers
- Use pandas for data manipulation and numpy for numerical operations
- Implement proper logging for debugging and monitoring

### Dependencies:
- Streamlit for web interface
- LangChain for LLM orchestration
- OpenAI, Anthropic, and Google GenerativeAI SDKs
- Pandas and NumPy for data handling
- python-dotenv for environment management

When suggesting code changes:
- Maintain the existing architecture and patterns
- Add proper error handling and user feedback
- Consider performance implications for large datasets
- Follow Python PEP 8 style guidelines
- Add helpful docstrings and comments for complex logic
