from .base import LlamaClient, console
from rich.panel import Panel

class SupplierAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supplier evaluation and management expert."
    
    def analyze(self, suppliers: str, criteria: str = "") -> str:
        console.print(Panel("🏭 Analyzing Suppliers", style="cyan"))
        prompt = f"""Analyze and rank suppliers:

Suppliers: {suppliers}
Evaluation Criteria: {criteria}

Evaluate:
1. Quality performance
2. Delivery reliability
3. Cost competitiveness
4. Financial stability
5. Risk profile
6. Capacity and scalability
7. Innovation capability
8. Recommendations for supplier mix"""
        return self.client.generate(prompt, self.system)
