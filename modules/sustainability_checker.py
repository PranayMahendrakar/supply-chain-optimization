from .base import LlamaClient, console
from rich.panel import Panel

class SustainabilityChecker:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supply chain sustainability expert."
    
    def check(self, supply_chain: str, goals: str = "") -> str:
        console.print(Panel("🌱 Checking Sustainability", style="green"))
        prompt = f"""Evaluate supply chain sustainability:

Supply Chain: {supply_chain}
Sustainability Goals: {goals}

Assess:
1. Carbon footprint analysis
2. Waste reduction opportunities
3. Ethical sourcing evaluation
4. Circular economy potential
5. Regulatory compliance
6. ESG score estimation
7. Improvement roadmap"""
        return self.client.generate(prompt, self.system)
