from .base import LlamaClient, console
from rich.panel import Panel

class BottleneckDetector:
    def __init__(self):
        self.client = LlamaClient()
        self.system = "You are a supply chain bottleneck detection specialist."
    
    def detect(self, process_data: str, performance_metrics: str = "") -> str:
        console.print(Panel("🔍 Detecting Bottlenecks", style="magenta"))
        prompt = f"""Identify supply chain bottlenecks:

Process Data: {process_data}
Performance Metrics: {performance_metrics}

Analyze:
1. Throughput constraints
2. Capacity limitations
3. Process inefficiencies
4. Information flow gaps
5. Resource constraints
6. Impact quantification
7. Prioritized resolution recommendations"""
        return self.client.generate(prompt, self.system)
