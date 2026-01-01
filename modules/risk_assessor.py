from .base import LlamaClient, console
from rich.panel import Panel

class RiskAssessor:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supply chain risk assessment expert."
    
    def assess(self, supply_chain: str, external_factors: str = "") -> str:
        console.print(Panel("⚠️ Assessing Risks", style="red"))
        prompt = f"""Assess supply chain risks:

Supply Chain Overview: {supply_chain}
External Factors: {external_factors}

Identify:
1. Supplier risks
2. Logistics risks
3. Demand volatility risks
4. Geopolitical risks
5. Natural disaster exposure
6. Single-point-of-failure vulnerabilities
7. Mitigation strategies for each risk
8. Risk priority matrix"""
        return self.client.generate(prompt, self.system)
