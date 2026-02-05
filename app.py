"""
LiteLLM Demo Prototype - Streamlit App
Main UI for demonstrating LiteLLM features
"""
import streamlit as st
from src.config import MODELS, validate_api_keys
from src.llm_router import create_router, make_completion
from src.mock_data import get_system_prompt, SAMPLE_QUERIES
from src.cost_tracker import CostTracker
from src.mlflow_setup import setup_mlflow, get_mlflow_ui_url

# Page configuration
st.set_page_config(
    page_title="LiteLLM Demo - Restaurant Discovery",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "router" not in st.session_state:
    st.session_state.router = None
if "cost_tracker" not in st.session_state:
    st.session_state.cost_tracker = CostTracker()
if "mlflow_enabled" not in st.session_state:
    st.session_state.mlflow_enabled = False
if "query_history" not in st.session_state:
    st.session_state.query_history = []
if "query" not in st.session_state:
    st.session_state.query = ""


def initialize_app():
    """Initialize router and MLflow"""
    if st.session_state.router is None:
        # Validate API keys
        missing_keys = validate_api_keys()
        if missing_keys:
            st.error(f"Missing API keys: {', '.join(missing_keys)}")
            st.info("Please add your API keys to the `.env` file")
            st.code("""
# .env file:
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
GEMINI_API_KEY=your-gemini-key-here
            """)
            st.stop()
        
        # Create router
        try:
            st.session_state.router = create_router()
            st.toast("LiteLLM Router initialized with 3 models", duration=3)
        except Exception as e:
            st.error(f"Failed to initialize router: {e}")
            st.stop()
        
        # Setup MLflow
        try:
            st.session_state.mlflow_enabled = setup_mlflow()
            if st.session_state.mlflow_enabled:
                st.toast("MLflow tracking enabled", duration=3)
        except Exception as e:
            st.warning(f"MLflow setup skipped: {e}")


def main():
    """Main application"""
    initialize_app()
    
    # Header
    st.title("LiteLLM Demo Prototype")
    st.markdown("**Restaurant Discovery with Multi-Model Comparison**")
    st.markdown("---")
    
    # Sidebar - Stats and Controls
    with st.sidebar:
        st.header("Session Stats")
        
        stats = st.session_state.cost_tracker.get_stats()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Queries", stats["total_queries"])
            st.metric("Total Tokens", f"{stats['total_tokens']:,}")
        with col2:
            st.metric("Total Cost", f"${stats['total_cost']:.4f}")
            st.metric("Avg Latency", f"{stats['average_latency']}s")
        
        st.markdown("---")
        
        # Model breakdown
        st.subheader("Cost by Model")
        for model_stat in stats["model_breakdown"]:
            if model_stat["queries"] > 0:
                st.text(f"{model_stat['model']}:")
                st.text(f"  ${model_stat['cost']:.4f} ({model_stat['queries']} queries)")
        
        st.markdown("---")
        
        # MLflow section
        st.subheader("MLflow Tracking")
        if st.session_state.mlflow_enabled:
            st.success("Tracking Enabled")
            st.markdown(f"[Open MLflow Dashboard]({get_mlflow_ui_url()})")
        else:
            st.info("MLflow disabled")
        
        st.markdown("---")
        
        # Cost projection
        st.subheader("Cost Projector")
        queries_per_day = st.number_input(
            "Expected queries/day",
            min_value=10,
            max_value=100000,
            value=1000,
            step=100,
        )
        
        if stats["total_queries"] > 0:
            monthly_cost = st.session_state.cost_tracker.estimate_monthly_cost(queries_per_day)
            st.metric("Est. Monthly Cost", f"${monthly_cost:,.2f}")
        
        st.markdown("---")
        
        # Reset button
        if st.button("Reset Session", use_container_width=True):
            st.session_state.cost_tracker.reset()
            st.session_state.query_history = []
            st.rerun()
    
    # Main content area - Two tabs
    tab1, tab2 = st.tabs(["Query Demo", "Comparison View"])
    
    # Tab 1: Single query
    with tab1:
        st.header("Restaurant Query Demo")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Model selector
            selected_model = st.selectbox(
                "Select Model",
                options=list(MODELS.keys()),
                format_func=lambda x: MODELS[x]["display_name"],
            )
            
            st.caption(f"{MODELS[selected_model]['description']}")
        
        with col2:
            simulate_failure = st.checkbox(
                "Simulate Failure (Demo Fallback)",
                help="Trigger automatic fallback to alternative model",
            )
        
        # Sample queries (must be before text_input to use callbacks)
        st.caption("Click to use these sample queries:")
        
        def set_query(sample_text):
            """Callback to set query value"""
            st.session_state.query = sample_text
        
        sample_cols = st.columns(3)
        for idx, sample in enumerate(SAMPLE_QUERIES[:6]):
            with sample_cols[idx % 3]:
                st.button(
                    sample, 
                    key=f"sample_{idx}", 
                    use_container_width=True,
                    on_click=set_query,
                    args=(sample,)
                )
        
        # Query input (bound to session state)
        query = st.text_input(
            "Enter your restaurant query:",
            placeholder="e.g., Find vegan restaurants in Miami",
            key="query",
        )
        
        # Search button
        if st.button("Search", type="primary", use_container_width=True):
            if not query:
                st.warning("Please enter a query")
            else:
                with st.spinner(f"Querying {MODELS[selected_model]['display_name']}..."):
                    # Prepare messages
                    messages = [
                        {"role": "system", "content": get_system_prompt()},
                        {"role": "user", "content": query},
                    ]
                    
                    # Make completion
                    result = make_completion(
                        st.session_state.router,
                        selected_model,
                        messages,
                        simulate_failure=simulate_failure,
                    )
                    
                    # Track cost
                    st.session_state.cost_tracker.add_query(result, selected_model, query)
                    
                    # Display results
                    if result["success"]:
                        st.toast("Query successful!", icon="✅", duration=3)
                        
                        # Response
                        st.markdown("### Results:")
                        st.markdown(result["content"])
                        
                        # Metrics
                        st.markdown("---")
                        metric_cols = st.columns(4)
                        with metric_cols[0]:
                            st.metric("Model Used", result["model_used"])
                        with metric_cols[1]:
                            st.metric("Latency", f"{result['latency_seconds']}s")
                        with metric_cols[2]:
                            st.metric("Cost", f"${result['cost_usd']:.4f}")
                        with metric_cols[3]:
                            st.metric("Tokens", result["total_tokens"])
                        
                        # Fallback indicator
                        if simulate_failure:
                            st.info(f"🔄 Automatic fallback activated! Primary model failed, used {result['model_used']} instead.")
                    
                    else:
                        st.error(f"Query failed: {result.get('error')}")
    
    # Tab 2: Model comparison
    with tab2:
        st.header("Multi-Model Comparison")
        
        st.markdown("Compare how different models respond to the same query")
        
        comparison_query = st.text_input(
            "Enter query for comparison:",
            placeholder="e.g., Find romantic restaurants with private dining",
            key="comparison_query",
        )
        
        if st.button("Compare All Models", type="primary", use_container_width=True):
            if not comparison_query:
                st.warning("Please enter a query")
            else:
                # Prepare messages
                messages = [
                    {"role": "system", "content": get_system_prompt()},
                    {"role": "user", "content": comparison_query},
                ]
                
                # Create columns for each model
                cols = st.columns(len(MODELS))
                
                results = {}
                
                for idx, (model_key, model_config) in enumerate(MODELS.items()):
                    with cols[idx]:
                        st.subheader(model_config["display_name"])
                        
                        with st.spinner(f"Querying..."):
                            result = make_completion(
                                st.session_state.router,
                                model_key,
                                messages,
                            )
                            
                            results[model_key] = result
                            st.session_state.cost_tracker.add_query(result, model_key, comparison_query)
                            
                            if result["success"]:
                                # Response
                                with st.expander("📝 Response", expanded=True):
                                    st.markdown(result["content"][:500] + "..." if len(result["content"]) > 500 else result["content"])
                                
                                # Metrics
                                st.metric("Latency", f"{result['latency_seconds']}s")
                                st.metric("Cost", f"${result['cost_usd']:.4f}")
                                st.metric("Tokens", result["total_tokens"])
                                
                                st.caption("✅ Success")
                            else:
                                st.error(f"Failed: {result.get('error')}")
                
                # Summary comparison
                st.markdown("---")
                st.subheader("Comparison Summary")
                
                if all(r["success"] for r in results.values()):
                    summary_cols = st.columns(3)
                    
                    # Fastest
                    fastest = min(results.items(), key=lambda x: x[1]["latency_seconds"])
                    with summary_cols[0]:
                        st.metric(
                            "Fastest",
                            MODELS[fastest[0]]["display_name"],
                            f"{fastest[1]['latency_seconds']}s",
                        )
                    
                    # Cheapest
                    cheapest = min(results.items(), key=lambda x: x[1]["cost_usd"])
                    with summary_cols[1]:
                        st.metric(
                            "Cheapest",
                            MODELS[cheapest[0]]["display_name"],
                            f"${cheapest[1]['cost_usd']:.4f}",
                        )
                    
                    # Most tokens
                    most_tokens = max(results.items(), key=lambda x: x[1]["total_tokens"])
                    with summary_cols[2]:
                        st.metric(
                            "Most Detailed",
                            MODELS[most_tokens[0]]["display_name"],
                            f"{most_tokens[1]['total_tokens']} tokens",
                        )
                    
                    # Show completion toast
                    st.toast("Comparison complete!", icon="📊", duration=3)


if __name__ == "__main__":
    main()