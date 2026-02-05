"""
Cost tracking and session statistics
"""
from datetime import datetime


class CostTracker:
    """Track costs and statistics across queries"""
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        """Reset all tracking data"""
        self.session_start = datetime.now()
        self.total_cost = 0.0
        self.total_queries = 0
        self.total_tokens = 0
        self.total_latency = 0.0
        self.model_costs = {
            "gpt-4o": 0.0,
            "claude-sonnet-4-5": 0.0,
            "gemini-2.5-flash": 0.0,
        }
        self.model_queries = {
            "gpt-4o": 0,
            "claude-sonnet-4-5": 0,
            "gemini-2.5-flash": 0,
        }
        self.query_history = []
    
    def add_query(self, result, model_name, query_text):
        """Add a query result to tracking"""
        cost = result.get("cost_usd", 0.0)
        tokens = result.get("total_tokens", 0)
        latency = result.get("latency_seconds", 0.0)
        
        self.total_cost += cost
        self.total_queries += 1
        self.total_tokens += tokens
        self.total_latency += latency
        
        # Track by model
        if model_name in self.model_costs:
            self.model_costs[model_name] += cost
            self.model_queries[model_name] += 1
        
        # Add to history
        self.query_history.append({
            "timestamp": datetime.now(),
            "model": model_name,
            "query": query_text[:100],  # Truncate for display
            "cost": cost,
            "tokens": tokens,
            "latency": latency,
            "success": result.get("success", False),
        })
    
    def get_stats(self):
        """Get current session statistics"""
        avg_latency = self.total_latency / self.total_queries if self.total_queries > 0 else 0
        
        return {
            "session_duration_minutes": (datetime.now() - self.session_start).seconds / 60,
            "total_cost": round(self.total_cost, 4),
            "total_queries": self.total_queries,
            "total_tokens": self.total_tokens,
            "average_latency": round(avg_latency, 2),
            "average_cost_per_query": round(self.total_cost / self.total_queries, 4) if self.total_queries > 0 else 0,
            "model_breakdown": self.get_model_breakdown(),
        }
    
    def get_model_breakdown(self):
        """Get cost and query breakdown by model"""
        breakdown = []
        
        for model in ["gpt-4o", "claude-sonnet-4-5", "gemini-2.5-flash"]:
            cost = self.model_costs[model]
            queries = self.model_queries[model]
            
            breakdown.append({
                "model": model,
                "cost": round(cost, 4),
                "queries": queries,
                "avg_cost": round(cost / queries, 4) if queries > 0 else 0,
                "percentage_of_total": round((cost / self.total_cost * 100), 1) if self.total_cost > 0 else 0,
            })
        
        return breakdown
    
    def estimate_monthly_cost(self, queries_per_day):
        """Estimate monthly cost based on average cost per query"""
        avg_cost = self.total_cost / self.total_queries if self.total_queries > 0 else 0
        monthly_queries = queries_per_day * 30
        return round(avg_cost * monthly_queries, 2)
    
    def get_recent_queries(self, limit=10):
        """Get recent query history"""
        return self.query_history[-limit:][::-1]  