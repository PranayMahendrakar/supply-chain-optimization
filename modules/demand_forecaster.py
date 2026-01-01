from .base import LlamaClient, console
from rich.panel import Panel

class DemandForecaster:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a demand forecasting expert for supply chains."
    
    def forecast(self, historical_data: str, factors: str = "") -> str:
        console.print(Panel("📈 Forecasting Demand", style="blue"))
        prompt = f"""Analyze demand patterns and forecast:

Historical Data: {historical_data}
External Factors: {factors}

Provide:
1. Demand trend analysis
2. Seasonality patterns
3. Short-term forecast (1-3 months)
4. Medium-term forecast (3-12 months)
5. Confidence intervals
6. Key influencing factors
7. Recommendations for inventory planning"""
        return self.client.generate(prompt, self.system)
