"""
Configuration management for LiteLLM Demo
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# MLflow Settings
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "./mlruns")
MLFLOW_EXPERIMENT_NAME = os.getenv("MLFLOW_EXPERIMENT_NAME", "LiteLLM_Restaurant_Demo")

# Model Configuration
MODELS = {
    "gpt-4o": {
        "display_name": "GPT-4o (OpenAI)",
        "litellm_model": "gpt-4o",
        "provider": "OpenAI",
        "description": "Fast, general-purpose model",
    },
    "gpt-5-mini":{
        "display_name": "GPT-5 Mini (OpenAI)",
        "litellm_model": "gpt-5-mini",
        "provider": "OpenAI",
        "description": "Fast, general-purpose model",
    },
    "gpt-4o-mini":{
        "display_name": "GPT-4o Mini (OpenAI)",
        "litellm_model": "gpt-4o-mini",
        "provider": "OpenAI",
        "description": "Fast, general-purpose model",
    },
    "claude-sonnet-4-5": {
        "display_name": "Claude Sonnet 4.5 (Anthropic)",
        "litellm_model": "claude-sonnet-4-5",
        "provider": "Anthropic",
        "description": "Excellent reasoning and analysis",
    },
    "gemini-2.5-flash": {
        "display_name": "Gemini 2.5 Flash (Google)",
        "litellm_model": "gemini/gemini-2.5-flash",
        "provider": "Google",
        "description": "Cost-effective with good quality",
    },
}

# LiteLLM Router Settings
ROUTER_SETTINGS = {
    "num_retries": 2,
    "timeout": 60,
    "fallback_models": {
        "gpt-4o": ["claude-sonnet-4-5", "gemini-2.5-flash"],
        "claude-sonnet-4-5": ["gpt-4o", "gemini-2.5-flash"],
        "gemini-2.5-flash": ["gpt-4o", "claude-sonnet-4-5"],
    },
}


def validate_api_keys():
    """Validate that required API keys are present"""
    missing_keys = []
    
    if not OPENAI_API_KEY or OPENAI_API_KEY == "sk-your-openai-key-here":
        missing_keys.append("OPENAI_API_KEY")
    
    if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "sk-ant-your-anthropic-key-here":
        missing_keys.append("ANTHROPIC_API_KEY")
    
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-key-here":
        missing_keys.append("GEMINI_API_KEY")
    
    return missing_keys