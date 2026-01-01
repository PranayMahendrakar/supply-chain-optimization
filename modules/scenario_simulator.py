from .base import LlamaClient, console
from rich.panel import Panel

class ScenarioSimulator:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supply chain scenario planning expert."
    
    def simulate(self, baseline: str, scenario: str) -> str:
        console.print(Panel("🎯 Simulating Scenario", style="blue"))
        prompt = f"""Simulate supply chain scenario:

Baseline State: {baseline}
Scenario: {scenario}

Model:
1. Impact on lead times
2. Cost implications
3. Capacity effects
4. Inventory requirements
5. Service level changes
6. Recovery timeline
7. Mitigation strategies"""
        return self.client.generate(prompt, self.system)
