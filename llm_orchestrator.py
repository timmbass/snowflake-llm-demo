import os
from typing import Dict, Any, Optional, List
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema.messages import HumanMessage, SystemMessage
import openai
import anthropic
import google.generativeai as genai

class LLMOrchestrator:
    """Orchestrates LLM interactions for data analysis and scenario generation"""
    
    def __init__(self):
        self.providers = {
            "openai": self._setup_openai,
            "anthropic": self._setup_anthropic,
            "google": self._setup_google
        }
        self.demo_mode = False
        
    def _check_api_keys(self) -> Dict[str, bool]:
        """Check which API keys are available and valid"""
        available_providers = {}
        
        # Check OpenAI
        openai_key = os.getenv("OPENAI_API_KEY")
        available_providers["openai"] = bool(openai_key and openai_key != "your_openai_api_key_here")
        
        # Check Anthropic
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        available_providers["anthropic"] = bool(anthropic_key and anthropic_key != "your_anthropic_api_key_here")
        
        # Check Google
        google_key = os.getenv("GOOGLE_API_KEY")
        available_providers["google"] = bool(google_key and google_key != "your_google_api_key_here")
        
        return available_providers
    
    def _setup_openai(self, model: str, temperature: float):
        """Setup OpenAI client"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OpenAI API key not found")
        
        return ChatOpenAI(
            model=model,
            temperature=temperature,
            openai_api_key=api_key
        )
    
    def _setup_anthropic(self, model: str, temperature: float):
        """Setup Anthropic client"""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("Anthropic API key not found")
        
        return ChatAnthropic(
            model=model,
            temperature=temperature,
            anthropic_api_key=api_key
        )
    
    def _setup_google(self, model: str, temperature: float):
        """Setup Google Gemini client"""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("Google API key not found")
        
        genai.configure(api_key=api_key)
        
        # Configure generation settings
        generation_config = {
            "temperature": temperature,
            "top_p": 1,
            "top_k": 1,
            "max_output_tokens": 2048,
        }
        
        return {
            "model": genai.GenerativeModel(model),
            "config": generation_config
        }
    
    def _create_data_analysis_prompt(self, question: str, data_context: str, analysis_type: str) -> str:
        """Create prompt for data analysis"""
        template = """You are a data analyst working with a unified data cloud platform. 
        
        Analysis Type: {analysis_type}
        
        Available Data Context:
        {data_context}
        
        User Question: {question}
        
        Please provide a comprehensive analysis that includes:
        1. Key insights from the data
        2. Relevant patterns or trends
        3. Data-driven conclusions
        4. Actionable recommendations
        
        Format your response in clear, business-friendly language with specific details from the data.
        """
        
        return template.format(
            analysis_type=analysis_type,
            data_context=data_context,
            question=question
        )
    
    def _create_scenario_prompt(self, scenario_prompt: str, data_context: str, 
                               time_horizon: str, scenario_type: str) -> str:
        """Create prompt for scenario generation"""
        template = """You are a strategic analyst specializing in scenario planning and forecasting.
        
        Scenario Type: {scenario_type}
        Time Horizon: {time_horizon}
        
        Available Data Context:
        {data_context}
        
        Scenario to Explore: {scenario_prompt}
        
        Please generate a detailed scenario analysis that includes:
        1. Scenario overview and assumptions
        2. Potential impacts on key metrics
        3. Timeline of expected changes
        4. Risk factors and mitigation strategies
        5. Strategic implications and recommendations
        
        Base your analysis on the provided data context and industry best practices.
        """
        
        return template.format(
            scenario_type=scenario_type,
            time_horizon=time_horizon,
            data_context=data_context,
            scenario_prompt=scenario_prompt
        )
    
    def _create_exploration_prompt(self, query: str, data_context: str) -> str:
        """Create prompt for data exploration"""
        template = """You are a data exploration assistant helping users understand their data.
        
        Available Data Context:
        {data_context}
        
        User Query: {query}
        
        Please provide a helpful response that:
        1. Addresses the specific question asked
        2. Provides relevant insights from the available data
        3. Suggests additional questions or analyses that might be valuable
        4. Explains any data patterns or structures that are relevant
        
        Be specific and reference the actual data available.
        """
        
        return template.format(
            data_context=data_context,
            query=query
        )
    
    def _execute_llm_request(self, prompt: str, provider: str, model: str, temperature: float) -> str:
        """Execute LLM request with the specified provider"""
        # Check if API keys are available
        available_providers = self._check_api_keys()
        
        if not any(available_providers.values()):
            self.demo_mode = True
            return "DEMO_MODE"
        
        if not available_providers.get(provider, False):
            # Try to fallback to an available provider
            for fallback_provider, available in available_providers.items():
                if available:
                    print(f"⚠️ {provider} not available, falling back to {fallback_provider}")
                    provider = fallback_provider
                    break
            else:
                self.demo_mode = True
                return "DEMO_MODE"
        
        try:
            if provider == "openai":
                client = self._setup_openai(model, temperature)
                messages = [HumanMessage(content=prompt)]
                response = client.invoke(messages)
                return response.content
                
            elif provider == "anthropic":
                client = self._setup_anthropic(model, temperature)
                messages = [HumanMessage(content=prompt)]
                response = client.invoke(messages)
                return response.content
                
            elif provider == "google":
                client_info = self._setup_google(model, temperature)
                response = client_info["model"].generate_content(
                    prompt,
                    generation_config=client_info["config"]
                )
                return response.text
                
            else:
                raise ValueError(f"Unsupported provider: {provider}")
                
        except Exception as e:
            error_msg = str(e)
            
            # Handle specific error types
            if "quota" in error_msg.lower() or "429" in error_msg:
                print(f"⚠️ API quota exceeded for {provider}. Switching to demo mode.")
                self.demo_mode = True
                return "DEMO_MODE"
            elif "401" in error_msg or "authentication" in error_msg.lower():
                print(f"⚠️ Authentication failed for {provider}. Check your API key.")
                self.demo_mode = True
                return "DEMO_MODE"
            else:
                return f"Error executing LLM request: {error_msg}"
    
    def _get_demo_response(self, prompt_type: str, question: str) -> str:
        """Generate demo responses when no API keys are available"""
        demo_responses = {
            "analysis": f"""
# Demo Analysis Results for: "{question}"

## Key Insights
Based on the simulated data analysis, here are the key findings:

• **Sales Trends**: The data shows a consistent upward trend with seasonal variations
• **Customer Segments**: Three distinct customer segments emerge with different purchasing patterns
• **Regional Performance**: The North and East regions show stronger performance than South and West
• **Product Categories**: Electronics and Home categories are the top performers

## Recommendations
1. **Focus on High-Performing Regions**: Increase marketing spend in North and East regions
2. **Segment-Specific Strategies**: Develop targeted campaigns for each customer segment
3. **Seasonal Planning**: Prepare for seasonal fluctuations with appropriate inventory management
4. **Product Portfolio**: Expand offerings in Electronics and Home categories

*Note: This is a demo response. Connect your API keys to get real AI-powered analysis.*
""",
            "scenario": f"""
# Demo Scenario Analysis for: "{question}"

## Scenario Overview
Based on the described scenario, here's a comprehensive analysis:

## Potential Impacts
• **Revenue Impact**: Estimated 15-25% change based on scenario parameters
• **Market Share**: Potential shift of 2-5 percentage points
• **Customer Behavior**: Expected changes in purchasing patterns and loyalty
• **Operational Requirements**: Resource allocation and capacity planning needs

## Timeline of Changes
- **Month 1-2**: Initial market reaction and customer awareness
- **Month 3-6**: Full impact realization and market adjustment
- **Month 6+**: New equilibrium and long-term effects

## Strategic Implications
1. **Risk Mitigation**: Develop contingency plans for negative scenarios
2. **Opportunity Capture**: Position to capitalize on positive outcomes
3. **Resource Planning**: Adjust staffing and inventory accordingly
4. **Competitive Response**: Monitor and respond to competitor actions

*Note: This is a demo response. Connect your API keys to get real AI-powered scenario analysis.*
""",
            "exploration": f"""
# Demo Data Exploration Results

## Data Overview
Your question: "{question}"

## Available Data Summary
- **Sales Data**: 654 daily records with regional and category breakdowns
- **Customer Data**: 5,000 customer profiles with demographics and behavior
- **Product Data**: 90 products across 5 categories with pricing and performance
- **Market Data**: Competitive landscape across 4 regions
- **Financial Data**: 24 months of financial performance metrics

## Key Data Points
• **Average Daily Sales**: $12,450
• **Top Customer Segment**: Mid-Career Premium (28% of customers)
• **Best Performing Product Category**: Electronics (35% of revenue)
• **Strongest Region**: North (32% of total sales)
• **Customer Lifetime Value**: Average $2,500

## Data Quality Notes
- All datasets are complete with no missing values
- Data spans from January 2023 to October 2024
- Regular patterns and realistic business relationships maintained

*Note: This is a demo response showing mock data insights. Connect your API keys to get real AI-powered data exploration.*
"""
        }
        
        return demo_responses.get(prompt_type, "Demo response not available for this query type.")
    
    def analyze_data(self, question: str, data_context: str, analysis_type: str,
                     provider: str, model: str, temperature: float) -> Dict[str, str]:
        """Perform data analysis using LLM"""
        prompt = self._create_data_analysis_prompt(question, data_context, analysis_type)
        
        response = self._execute_llm_request(prompt, provider, model, temperature)
        
        # Handle demo mode
        if response == "DEMO_MODE" or self.demo_mode:
            demo_response = self._get_demo_response("analysis", question)
            return {
                "analysis": demo_response,
                "recommendations": "See analysis above for recommendations."
            }
        
        # Parse response to extract analysis and recommendations
        parts = response.split("Recommendations:")
        analysis = parts[0].strip()
        recommendations = parts[1].strip() if len(parts) > 1 else ""
        
        return {
            "analysis": analysis,
            "recommendations": recommendations
        }
    
    def generate_scenario(self, scenario_prompt: str, data_context: str, 
                         time_horizon: str, scenario_type: str,
                         provider: str, model: str, temperature: float) -> Dict[str, str]:
        """Generate scenario analysis using LLM"""
        prompt = self._create_scenario_prompt(scenario_prompt, data_context, time_horizon, scenario_type)
        
        response = self._execute_llm_request(prompt, provider, model, temperature)
        
        # Handle demo mode
        if response == "DEMO_MODE" or self.demo_mode:
            demo_response = self._get_demo_response("scenario", scenario_prompt)
            return {
                "scenario": demo_response,
                "implications": "See scenario analysis above for strategic implications."
            }
        
        # Parse response to extract scenario and implications
        parts = response.split("Strategic implications:")
        scenario = parts[0].strip()
        implications = parts[1].strip() if len(parts) > 1 else ""
        
        return {
            "scenario": scenario,
            "implications": implications
        }
    
    def explore_data(self, query: str, data_context: str,
                     provider: str, model: str, temperature: float) -> str:
        """Explore data using natural language queries"""
        prompt = self._create_exploration_prompt(query, data_context)
        
        response = self._execute_llm_request(prompt, provider, model, temperature)
        
        # Handle demo mode
        if response == "DEMO_MODE" or self.demo_mode:
            return self._get_demo_response("exploration", query)
        
        return response
