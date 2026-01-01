from .base import LlamaClient, console
from rich.panel import Panel
from datetime import datetime

class ReportGenerator:
    def __init__(self):
        self.client = LlamaClient()
    
    def generate(self, analyses: dict) -> str:
        console.print(Panel("📊 Generating Report", style="cyan"))
        
        report = f"""# Supply Chain Analysis Report

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

"""
        for section, content in analyses.items():
            report += f"## {section.replace('_', ' ').title()}\n\n{content}\n\n---\n\n"
        
        return report
    
    def save(self, report: str, filename: str = "supply_chain_report.md"):
        with open(filename, "w") as f:
            f.write(report)
        console.print(f"[green]Report saved: {filename}[/green]")
