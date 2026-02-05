"""
MLflow integration for experiment tracking
"""
import mlflow
from src.config import MLFLOW_TRACKING_URI, MLFLOW_EXPERIMENT_NAME


def setup_mlflow():
    """
    Setup MLflow tracking with LiteLLM integration
    """
    mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)  
    
    # Create or get experiment
    try:
        experiment = mlflow.get_experiment_by_name(MLFLOW_EXPERIMENT_NAME)
        if experiment is None:
            experiment_id = mlflow.create_experiment(MLFLOW_EXPERIMENT_NAME)
        else:
            experiment_id = experiment.experiment_id
        
        mlflow.set_experiment(MLFLOW_EXPERIMENT_NAME)
        
    except Exception as e:
        print(f"MLflow setup warning: {e}")
        return False
    
    # Enable automatic LiteLLM logging to MLflow
    try:
        mlflow.litellm.autolog()
        print(f"MLflow tracking enabled: {MLFLOW_TRACKING_URI}")
        print(f"Experiment: {MLFLOW_EXPERIMENT_NAME}")
        return True
    except Exception as e:
        print(f"MLflow autolog warning: {e}")
        return False


def log_manual_metrics(model_name, query, result):
    """
    Manually log additional metrics to MLflow
    (autolog handles most, but this adds custom info)
    """
    try:
        with mlflow.start_run(run_name=f"Query_{model_name}"):
            # Log parameters
            mlflow.log_param("model", model_name)
            mlflow.log_param("query_length", len(query))
            
            # Log metrics
            mlflow.log_metric("cost_usd", result.get("cost_usd", 0.0))
            mlflow.log_metric("latency_seconds", result.get("latency_seconds", 0.0))
            mlflow.log_metric("total_tokens", result.get("total_tokens", 0))
            mlflow.log_metric("input_tokens", result.get("input_tokens", 0))
            mlflow.log_metric("output_tokens", result.get("output_tokens", 0))
            
            # Log text (truncated)
            mlflow.log_text(query[:500], "query.txt")
            if result.get("content"):
                mlflow.log_text(result["content"][:500], "response.txt")
    
    except Exception as e:
        print(f"MLflow logging skipped: {e}")


def get_mlflow_ui_url():
    """Get MLflow UI URL"""
    return "http://127.0.0.1:5000"


def check_mlflow_running():
    """Check if MLflow UI is accessible"""
    import requests
    
    try:
        response = requests.get(get_mlflow_ui_url(), timeout=2)
        return response.status_code == 200
    except:
        return False