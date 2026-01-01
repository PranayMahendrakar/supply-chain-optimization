from .base import LlamaClient, console
from rich.panel import Panel

class RoutePlanner:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a logistics route optimization expert."
    
    def plan(self, origins: str, destinations: str, constraints: str = "") -> str:
        console.print(Panel("🚛 Planning Routes", style="yellow"))
        prompt = f"""Optimize delivery routes:

Origins: {origins}
Destinations: {destinations}
Constraints: {constraints}

Provide:
1. Optimal route sequences
2. Vehicle utilization recommendations
3. Time window optimizations
4. Multi-stop planning
5. Cost per route estimates
6. Alternative scenarios
7. Fuel efficiency suggestions"""
        return self.client.generate(prompt, self.system)
