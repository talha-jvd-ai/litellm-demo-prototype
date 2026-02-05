"""
LiteLLM Router setup with fallbacks and retry logic
"""
from litellm import Router
import os
from src.config import (
    OPENAI_API_KEY,
    ANTHROPIC_API_KEY,
    GEMINI_API_KEY,
    ROUTER_SETTINGS,
)


def create_router():
    """
    Create and configure LiteLLM Router with multiple models and fallback logic
    
    - Router for load balancing and fallbacks
    - num_retries for automatic retries on failures
    - fallbacks for seamless failover between models
    - timeout to prevent hanging requests
    """
    
    # Set API keys in environment (LiteLLM reads from os.environ)
    os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
    os.environ["ANTHROPIC_API_KEY"] = ANTHROPIC_API_KEY
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
    
    # Define model list with configuration
    model_list = [
        {
            "model_name": "gpt-4o",
            "litellm_params": {
                "model": "gpt-4o",
                "api_key": OPENAI_API_KEY,
            },
        },
        {
            "model_name": "gpt-5-mini",
            "litellm_params": {
                "model": "gpt-5-mini",
                "api_key": OPENAI_API_KEY,
            },
        },
        {
            "model_name": "gpt-4o-mini",
            "litellm_params": {
                "model": "gpt-4o-mini",
                "api_key": OPENAI_API_KEY,
            },
        },
        {
            "model_name": "claude-sonnet-4-5",
            "litellm_params": {
                "model": "claude-sonnet-4-5",
                "api_key": ANTHROPIC_API_KEY,
            },
        },
        {
            "model_name": "gemini-2.5-flash",
            "litellm_params": {
                "model": "gemini/gemini-2.5-flash",
                "api_key": GEMINI_API_KEY,
            },
        },
    ]
    
    router = Router(
        model_list=model_list,
        # Automatic retries on failures
        num_retries=ROUTER_SETTINGS["num_retries"],
        # Request timeout
        timeout=ROUTER_SETTINGS["timeout"],
        # Fallback configuration: if primary fails
        fallbacks=[
            {"gpt-4o": ["claude-sonnet-4-5", "gemini-2.5-flash"]},
            {"claude-sonnet-4-5": ["gpt-4o", "gemini-2.5-flash"]},
            {"gemini-2.5-flash": ["gpt-4o", "claude-sonnet-4-5"]},
            {"gpt-5-mini": ["claude-sonnet-4-5", "gemini-2.5-flash"]},  
            {"gpt-4o-mini": ["claude-sonnet-4-5", "gemini-2.5-flash"]},
        ],
        # Enable verbose logging for debugging
        set_verbose=False,
    )
    
    return router


def make_completion(router, model_name, messages, simulate_failure=False):
    """
    Make a completion request through the router
    
    Args:
        router: LiteLLM Router instance
        model_name: Model to use (e.g., "gpt-4o")
        messages: List of message dicts with "role" and "content"
        simulate_failure: If True, trigger fallback for demo purposes
    
    Returns:
        dict: Response with content, cost, latency, and metadata
    """
    import time
    
    start_time = time.time()
    
    try:
        # Normal completion request
        response = router.completion(
            model=model_name,
            messages=messages,
            temperature=0.7,
            mock_testing_fallbacks=simulate_failure,  
        )
        
        latency = time.time() - start_time
        
        # Extract response details
        result = {
            "content": response.choices[0].message.content,
            "model_used": response.model,
            "latency_seconds": round(latency, 2),
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens,
            "cost_usd": getattr(response, "_hidden_params", {}).get("response_cost", 0.0),
            "success": True,
        }
        
        return result
        
    except Exception as e:
        latency = time.time() - start_time
        
        return {
            "content": None,
            "model_used": model_name,
            "latency_seconds": round(latency, 2),
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "cost_usd": 0.0,
            "success": False,
            "error": str(e),
        }