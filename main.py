import streamlit as st
import pandas as pd
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
import os
from dotenv import load_dotenv

from llm_orchestrator import LLMOrchestrator
from data_context import DataContext

# Load environment variables
load_dotenv()

class StreamlitApp:
    def __init__(self):
        self.llm_orchestrator = LLMOrchestrator()
        self.data_context = DataContext()
        
    def setup_page_config(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title="Snowflake LLM Demo",
            page_icon="❄️",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
    def render_sidebar(self):
        """Render the sidebar with configuration options"""
        with st.sidebar:
            st.title("⚙️ Configuration")
            
            # API Status Check
            api_status = self._check_api_status()
            working_providers = [provider for provider, status in api_status.items() if status]
            
            if not working_providers:
                st.error("🔑 No API keys active")
                st.info("Demo mode enabled")
            else:
                st.success(f"✅ Active: {', '.join(working_providers)}")
            
            # LLM Provider Selection
            available_providers = ["openai", "anthropic", "google"]
            if working_providers:
                # Show only working providers first, then others
                sorted_providers = working_providers + [p for p in available_providers if p not in working_providers]
            else:
                sorted_providers = available_providers
            
            provider = st.selectbox(
                "Select LLM Provider",
                sorted_providers,
                index=0,
                help="Choose your preferred LLM provider. Demo responses will be used if API keys are missing or quota exceeded."
            )
            
            # Show status for selected provider
            if provider in working_providers:
                st.success(f"✅ {provider.title()} ready")
            else:
                st.warning(f"⚠️ {provider.title()} not configured")
            
            # Model Selection based on provider
            model_options = {
                "openai": ["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"],
                "anthropic": ["claude-3-opus-20240229", "claude-3-sonnet-20240229", "claude-3-haiku-20240307"],
                "google": ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash", "gemini-flash-latest"]
            }
            
            model = st.selectbox(
                "Select Model",
                model_options[provider],
                index=0
            )
            
            # Data Context Selection
            st.subheader("📊 Data Context")
            available_datasets = self.data_context.get_available_datasets()
            selected_datasets = st.multiselect(
                "Select datasets to include",
                available_datasets,
                default=available_datasets[:2] if available_datasets else []
            )
            
            # Temperature setting
            temperature = st.slider(
                "Temperature",
                min_value=0.0,
                max_value=2.0,
                value=0.7,
                step=0.1
            )
            
            return {
                "provider": provider,
                "model": model,
                "datasets": selected_datasets,
                "temperature": temperature
            }
    
    def render_main_interface(self, config: Dict[str, Any]):
        """Render the main interface"""
        st.title("❄️ Snowflake LLM Demo")
        st.markdown("*Unified Data Cloud Analysis with Generative AI*")
        
        # Create tabs for different analysis types
        tab1, tab2, tab3 = st.tabs(["📈 Data Analysis", "🔮 Scenario Generation", "🔍 Data Exploration"])
        
        with tab1:
            self.render_data_analysis_tab(config)
            
        with tab2:
            self.render_scenario_generation_tab(config)
            
        with tab3:
            self.render_data_exploration_tab(config)
    
    def render_data_analysis_tab(self, config: Dict[str, Any]):
        """Render data analysis interface"""
        st.subheader("📈 Data Analysis")
        
        user_question = st.text_area(
            "What would you like to analyze?",
            placeholder="e.g., What are the key trends in our sales data? How do customer segments compare?",
            height=100
        )
        
        analysis_type = st.selectbox(
            "Analysis Type",
            ["Descriptive", "Predictive", "Diagnostic", "Prescriptive"]
        )
        
        if st.button("🔍 Analyze Data", type="primary"):
            if user_question:
                with st.spinner("Analyzing data..."):
                    # Get data context
                    context_data = self.data_context.get_context_for_datasets(config["datasets"])
                    
                    # Generate analysis
                    result = self.llm_orchestrator.analyze_data(
                        question=user_question,
                        data_context=context_data,
                        analysis_type=analysis_type,
                        provider=config["provider"],
                        model=config["model"],
                        temperature=config["temperature"]
                    )
                    
                    # Display results
                    if "Demo Analysis Results" in result["analysis"]:
                        st.info("🎭 **Demo Mode Active** - This is a simulated response")
                        st.markdown("### 📋 Demo Analysis Results")
                        st.markdown(result["analysis"])
                    else:
                        st.success("Analysis Complete!")
                        st.markdown("### 📋 Analysis Results")
                        st.markdown(result["analysis"])
                    
                    if result.get("recommendations"):
                        st.markdown("### 💡 Recommendations")
                        st.markdown(result["recommendations"])
            else:
                st.warning("Please enter a question to analyze.")
    
    def render_scenario_generation_tab(self, config: Dict[str, Any]):
        """Render scenario generation interface"""
        st.subheader("🔮 Scenario Generation")
        
        scenario_prompt = st.text_area(
            "Describe the scenario you want to explore:",
            placeholder="e.g., What if our main competitor reduced prices by 20%? How would a new product launch affect our market share?",
            height=100
        )
        
        col1, col2 = st.columns(2)
        with col1:
            time_horizon = st.selectbox(
                "Time Horizon",
                ["1 month", "3 months", "6 months", "1 year", "2 years"]
            )
        
        with col2:
            scenario_type = st.selectbox(
                "Scenario Type",
                ["Optimistic", "Realistic", "Pessimistic", "Custom"]
            )
        
        if st.button("🔮 Generate Scenario", type="primary"):
            if scenario_prompt:
                with st.spinner("Generating scenario..."):
                    # Get data context
                    context_data = self.data_context.get_context_for_datasets(config["datasets"])
                    
                    # Generate scenario
                    result = self.llm_orchestrator.generate_scenario(
                        scenario_prompt=scenario_prompt,
                        data_context=context_data,
                        time_horizon=time_horizon,
                        scenario_type=scenario_type,
                        provider=config["provider"],
                        model=config["model"],
                        temperature=config["temperature"]
                    )
                    
                    # Display results
                    if "Demo Scenario Analysis" in result["scenario"]:
                        st.info("🎭 **Demo Mode Active** - This is a simulated response")
                        st.markdown("### 🎯 Demo Scenario Analysis")
                        st.markdown(result["scenario"])
                    else:
                        st.success("Scenario Generated!")
                        st.markdown("### 🎯 Scenario Analysis")
                        st.markdown(result["scenario"])
                    
                    if result.get("implications"):
                        st.markdown("### 🎲 Key Implications")
                        st.markdown(result["implications"])
            else:
                st.warning("Please describe a scenario to explore.")
    
    def render_data_exploration_tab(self, config: Dict[str, Any]):
        """Render data exploration interface"""
        st.subheader("🔍 Data Exploration")
        
        # Show available datasets
        if config["datasets"]:
            for dataset_name in config["datasets"]:
                with st.expander(f"📊 {dataset_name}", expanded=True):
                    dataset_info = self.data_context.get_dataset_info(dataset_name)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Records", dataset_info.get("record_count", "N/A"))
                        st.metric("Columns", dataset_info.get("column_count", "N/A"))
                    
                    with col2:
                        st.write("**Data Type:**", dataset_info.get("data_type", "N/A"))
                        st.write("**Last Updated:**", dataset_info.get("last_updated", "N/A"))
                    
                    # Show sample data
                    if dataset_info.get("sample_data"):
                        st.markdown("**Sample Data:**")
                        if isinstance(dataset_info["sample_data"], dict):
                            st.json(dataset_info["sample_data"])
                        else:
                            st.dataframe(dataset_info["sample_data"])
        else:
            st.info("No datasets selected. Please select datasets from the sidebar.")
        
        # Natural language data exploration
        st.markdown("---")
        exploration_query = st.text_input(
            "Ask a question about your data:",
            placeholder="e.g., Show me a summary of the customer data, What columns are available in the sales dataset?"
        )
        
        if st.button("🔍 Explore", type="primary"):
            if exploration_query:
                with st.spinner("Exploring data..."):
                    context_data = self.data_context.get_context_for_datasets(config["datasets"])
                    
                    result = self.llm_orchestrator.explore_data(
                        query=exploration_query,
                        data_context=context_data,
                        provider=config["provider"],
                        model=config["model"],
                        temperature=config["temperature"]
                    )
                    
                    st.markdown("### 🔍 Exploration Results")
                    if "Demo Data Exploration" in result:
                        st.info("🎭 **Demo Mode Active** - This is a simulated response")
                    st.markdown(result)
    
    def run(self):
        """Main app runner"""
        self.setup_page_config()
        
        # Check API keys and show status
        api_status = self._check_api_status()
        
        if not any(api_status.values()):
            st.error("🔑 **No API keys configured!**")
            st.markdown("""
            To use this demo application, you need to configure at least one LLM provider API key:
            
            1. **Edit your `.env` file** and add your API key(s):
               - OpenAI: `OPENAI_API_KEY=sk-your-key-here`
               - Anthropic: `ANTHROPIC_API_KEY=sk-ant-your-key-here`
               - Google: `GOOGLE_API_KEY=your-google-key-here`
            
            2. **Get API keys from:**
               - [OpenAI Platform](https://platform.openai.com/api-keys)
               - [Anthropic Console](https://console.anthropic.com/)
               - [Google AI Studio](https://aistudio.google.com/app/apikey)
            
            3. **Restart the application** after adding your keys
            
            For now, you can explore the interface and see demo responses.
            """)
            st.info("💡 **Demo Mode**: You can still explore the interface with simulated responses!")
        else:
            working_providers = [provider for provider, status in api_status.items() if status]
            if len(working_providers) < len(api_status):
                missing_providers = [provider for provider, status in api_status.items() if not status]
                st.warning(f"⚠️ Some API keys missing: {', '.join(missing_providers)}. You can still use: {', '.join(working_providers)}")
            else:
                st.success("✅ All API keys configured!")
        
        # Render interface
        config = self.render_sidebar()
        self.render_main_interface(config)
    
    def _check_api_status(self) -> Dict[str, bool]:
        """Check which API keys are properly configured"""
        return self.llm_orchestrator._check_api_keys()

if __name__ == "__main__":
    app = StreamlitApp()
    app.run()
