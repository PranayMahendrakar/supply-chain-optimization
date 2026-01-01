from .base import LlamaClient, console
from rich.panel import Panel

class InventoryOptimizer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are an inventory optimization specialist."
    
    def optimize(self, inventory_data: str, constraints: str = "") -> str:
        console.print(Panel("📦 Optimizing Inventory", style="green"))
        prompt = f"""Optimize inventory levels:

Current Inventory: {inventory_data}
Constraints: {constraints}

Analyze:
1. Optimal reorder points
2. Safety stock recommendations
3. EOQ calculations
4. ABC analysis
5. Slow-moving inventory identification
6. Carrying cost reduction strategies
7. Service level optimization"""
        return self.client.generate(prompt, self.system)
