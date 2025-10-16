# ❄️ Snowflake LLM Demo

A unified data cloud analysis platform powered by Generative AI, built with Streamlit and multiple LLM providers.

## 🚀 Features

### Core Components
- **Interactive Streamlit UI**: Fast, responsive web interface for data analysis
- **Multi-LLM Support**: Integration with OpenAI GPT-4, Anthropic Claude, and Google Gemini
- **Mock Data Context**: Realistic business datasets simulating a unified data cloud
- **Intelligent Analysis**: Data analysis, scenario generation, and natural language data exploration

### Analysis Capabilities
- **📈 Data Analysis**: Descriptive, predictive, diagnostic, and prescriptive analytics
- **🔮 Scenario Generation**: Strategic scenario planning with different time horizons
- **🔍 Data Exploration**: Natural language queries for data understanding

### Mock Datasets
- **Sales Data**: Daily sales with regional, category, and channel dimensions
- **Customer Data**: Customer demographics, segments, and behavior patterns
- **Product Data**: Product catalog with pricing, inventory, and performance metrics
- **Market Data**: Competitive analysis and market positioning
- **Financial Data**: Revenue, costs, profits, and cash flow trends

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Frontend/UI | Streamlit | Interactive web interface for user input and results display |
| LLM Orchestration | LangChain + Direct SDKs | API management, prompt templates, and response structuring |
| Data Context | Python + Pandas | Mock data simulation representing unified data cloud |
| LLM APIs | OpenAI, Anthropic, Google | Generative AI for reasoning, analysis, and scenario generation |

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- API keys for at least one LLM provider (OpenAI, Anthropic, or Google)

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd /Users/timothybass/snowflake_demo
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your API keys:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here  
   GOOGLE_API_KEY=your_google_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run main.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 🎯 Usage Guide

### Getting Started
1. **Select LLM Provider**: Choose from OpenAI, Anthropic, or Google in the sidebar
2. **Choose Model**: Select the specific model (e.g., GPT-4o, Claude-3, Gemini-1.5)
3. **Select Datasets**: Pick which mock datasets to include in your analysis
4. **Adjust Temperature**: Control the creativity/randomness of AI responses

### Data Analysis Tab
- Enter questions about your data trends, patterns, or insights
- Choose analysis type: Descriptive, Predictive, Diagnostic, or Prescriptive
- Get comprehensive analysis with actionable recommendations

### Scenario Generation Tab
- Describe hypothetical scenarios for strategic planning
- Set time horizons and scenario types (Optimistic, Realistic, Pessimistic)
- Receive detailed scenario analysis with strategic implications

### Data Exploration Tab
- View dataset summaries and sample data
- Ask natural language questions about data structure and content
- Get immediate insights about your available data

## 🗂️ Project Structure

```
snowflake_demo/
├── main.py                    # Streamlit application entry point
├── llm_orchestrator.py        # LLM integration and prompt management
├── data_context.py           # Mock data generation and management
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .github/
│   └── copilot-instructions.md  # AI coding assistant instructions
└── mock_data/               # Generated CSV/JSON datasets (auto-created)
    ├── sales_data.csv
    ├── customer_data.csv
    ├── product_data.csv
    ├── market_data.csv
    └── financial_data.csv
```

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: OpenAI API key for GPT models
- `ANTHROPIC_API_KEY`: Anthropic API key for Claude models
- `GOOGLE_API_KEY`: Google API key for Gemini models
- `DEFAULT_LLM_PROVIDER`: Default provider (openai, anthropic, google)
- `DEFAULT_MODEL`: Default model name
- `STREAMLIT_SERVER_PORT`: Server port (default: 8501)

### Supported Models
- **OpenAI**: gpt-4o, gpt-4-turbo, gpt-3.5-turbo
- **Anthropic**: claude-3-opus-20240229, claude-3-sonnet-20240229, claude-3-haiku-20240307
- **Google**: gemini-1.5-pro, gemini-1.5-flash, gemini-pro

## 📊 Mock Data Details

The application generates realistic mock datasets that simulate a business data cloud:

### Sales Data
- Daily sales transactions with seasonal patterns
- Regional breakdown (North, South, East, West)
- Product categories and sales channels
- Order counts and revenue amounts

### Customer Data
- 5,000 customer profiles with demographics
- Income-based segmentation
- Churn risk assessment
- Lifetime value calculations

### Product Data
- Multi-category product catalog
- Pricing, costs, and margin analysis
- Inventory levels and supplier information
- Customer ratings and reviews

### Market Data
- Competitive landscape analysis
- Market share by region and competitor
- Pricing indices and brand awareness metrics
- Advertising spend tracking

### Financial Data
- 24 months of financial performance
- Revenue, costs, and profitability trends
- Cash flow and accounts receivable
- Growth patterns and seasonality

## 🚀 Deployment

### Local Development
```bash
streamlit run main.py
```

### Streamlit Cloud
1. Push code to GitHub repository
2. Connect to Streamlit Cloud
3. Add environment variables in Streamlit Cloud settings
4. Deploy with one click

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Common Issues

**Import Errors**: Install all dependencies with `pip install -r requirements.txt`

**API Key Errors**: Ensure API keys are correctly set in `.env` file

**Port Conflicts**: Change the port in `.env` or run with custom port:
```bash
streamlit run main.py --server.port 8502
```

**Data Generation Issues**: Delete `mock_data/` folder to regenerate datasets

### Getting Help
- Check the Streamlit documentation: https://docs.streamlit.io/
- Review LangChain documentation: https://python.langchain.com/
- File issues on the project repository

## 🎯 Next Steps

- **Real Data Integration**: Connect to actual Snowflake or other data sources
- **Advanced Analytics**: Add machine learning models and predictions
- **User Authentication**: Implement user management and permissions
- **Dashboard Export**: Add PDF/Excel export capabilities
- **Real-time Data**: Stream live data updates and alerts
