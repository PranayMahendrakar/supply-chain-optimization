from .base import LlamaClient, console
from rich.panel import Panel

class CostAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supply chain cost analysis expert."
    
    def analyze(self, cost_data: str, benchmarks: str = "") -> str:
        console.print(Panel("💰 Analyzing Costs", style="green"))
        prompt = f"""Analyze supply chain costs:

Cost Data: {cost_data}
Industry Benchmarks: {benchmarks}

Provide:
1. Total cost of ownership breakdown
2. Cost drivers analysis
3. Benchmark comparison
4. Hidden cost identification
5. Cost reduction opportunities
6. Make vs. buy recommendations
7. ROI projections for improvements"""
        return self.client.generate(prompt, self.system)
