# LiteLLM Demo Prototype - Restaurant Discovery

A demonstration project showcasing LiteLLM's Python SDK capabilities with MLflow integration for AI model comparison.

## Project Overview

This prototype demonstrates:
- **Model Switching**: Toggle between GPT-4o, Claude Sonnet 4, and Gemini 2.5 Pro with one click
- **Cost Tracking**: Real-time cost monitoring per query and session
- **Automatic Fallbacks**: Seamless failover when primary model fails
- **MLflow Integration**: Automatic experiment tracking and logging
- **Live Comparison**: Side-by-side model performance comparison

**Tech Stack:**
- LiteLLM Python SDK (Router with fallbacks/retries)
- MLflow (experiment tracking)
- Streamlit (web UI)
- Python 3.13.5

---

## Quick Start (Using uv)

### Step 1: Install uv

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Alternative (using pip):**
```bash
pip install uv
```

Verify installation:
```bash
uv --version
```

---

### Step 2: Clone/Extract Project

```bash
cd litellm-demo-prototype
```

---

### Step 3: Setup Environment Variables

Create `.env` file in project root:

```bash
# Copy template
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# Required: Add your API keys
OPENAI_API_KEY=sk-your-openai-key-here
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here
GEMINI_API_KEY=your-gemini-key-here

# Optional: MLflow tracking
MLFLOW_TRACKING_URI=./mlruns
```

**Where to get API keys:**
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/settings/keys
- Google Gemini: https://aistudio.google.com/app/apikey

---

### Step 4: Install Dependencies with uv

**Option A: Automatic (Recommended)**
```bash
# uv automatically creates venv and installs dependencies
uv sync
```

**Option B: Manual**
```bash
# Create virtual environment 
uv venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt
```

---

### Step 5: Run the Demo

```bash
# Using uv (recommended - automatically handles venv)
uv run streamlit run app.py

# Or, if venv is activated:
streamlit run app.py
```

The demo will open in your browser at `http://localhost:8501`

---

## How to Use the Demo

### 1. Basic Query Test
1. Select a model from dropdown (GPT-4o, Claude, or Gemini)
2. Enter a query: e.g., "Find vegan restaurants in Miami"
3. Click **Search**
4. View results + cost/latency stats

### 2. Model Comparison
1. Enter a query
2. Click **Compare All Models**
3. See side-by-side results from all 3 models
4. Compare costs, latency, and response quality

### 3. Fallback Demo
1. Click **Simulate GPT-4o Failure**
2. Watch automatic fallback to Claude
3. Results still appear seamlessly

### 4. Cost Tracking
- Real-time cost counter in sidebar
- Session totals by model
- Cost projection calculator

### 5. MLflow Dashboard
1. Click **Open MLflow UI** button
2. View experiment tracking
3. Compare model performance metrics

---

## Project Structure

```
litellm-demo-prototype/
├── README.md                 
├── .env.example            # Environment template
├── .env                    # Your API keys (create this)
├── pyproject.toml          # uv project config
├── requirements.txt        # Dependencies
├── app.py                  # Streamlit UI
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration
│   ├── llm_router.py      # LiteLLM Router setup
│   ├── cost_tracker.py    # Cost tracking
│   ├── mock_data.py       # Sample restaurant data
│   └── mlflow_setup.py    # MLflow integration
└── mlruns/                # MLflow experiment data (auto-created)
```

---

## uv Commands Reference

### Project Management
```bash
# Create new project
uv init my-project

# Install dependencies from pyproject.toml
uv sync

# Add a new package
uv add package-name

# Remove a package
uv remove package-name

# Update all dependencies
uv lock --upgrade
```

### Running Code
```bash
# Run Python file (auto-manages venv)
uv run python script.py

# Run with specific Python version
uv run --python 3.13 python script.py

# Run Streamlit app
uv run streamlit run app.py
```

### Virtual Environments
```bash
# Create venv
uv venv

# Create with specific Python version
uv venv --python 3.13

# Show current venv
uv venv --python-executable
```

### Python Version Management
```bash
# Install Python version
uv python install 3.13

# List installed versions
uv python list

# Set project Python version
uv python pin 3.13
```

---

## Testing Different Models

The demo includes 3 models pre-configured:

| Model | Provider | Speed | Cost | Best For |
|-------|----------|-------|------|----------|
| **GPT-4o** | OpenAI | Fast | Medium | General queries |
| **Claude Sonnet 4.5** | Anthropic | Medium | Higher | Complex reasoning |
| **Gemini 2.5 Flash** | Google | Fast | Lower | Cost-effective |

Try the same query across all models to compare!

---

## MLflow Features

### Automatic Logging
Every query automatically logs:
- Model used
- Input prompt
- Response text
- Token counts
- Cost
- Latency

### View Experiments
```bash
# Start MLflow UI
uv run mlflow ui

# Or
mlflow ui
```

Navigate to `http://localhost:5000`

### Query Experiments
```python
import mlflow

# Get all runs
runs = mlflow.search_runs()

# Filter by model
gpt_runs = mlflow.search_runs(filter_string="params.model = 'gpt-4o'")
```

---

## Demo Features Explained

### 1. LiteLLM Router
- Unified API for all 3 models
- One line of code to switch models
- Automatic retry on failures

### 2. Fallback System
```python
fallbacks=[
    {"gpt-4o": ["claude-sonnet-4", "gemini-2.5-pro"]},
    {"claude-sonnet-4": ["gpt-4o", "gemini-2.5-pro"]},
    {"gemini-2.5-pro": ["gpt-4o", "claude-sonnet-4"]}
]
```

### 3. Cost Tracking
- Automatic per-query cost calculation
- Session totals
- Cost projections for scale

### 4. MLflow Integration
```python
import mlflow
mlflow.litellm.autolog() 
```

---

## Resources

- [LiteLLM Docs](https://docs.litellm.ai/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [MLflow Docs](https://mlflow.org/docs/latest/index.html)
- [Streamlit Docs](https://docs.streamlit.io/)

---
