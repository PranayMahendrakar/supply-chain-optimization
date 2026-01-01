#!/usr/bin/env python3
"""
Supply Chain Optimization Assistant
Analyzes supply chain data and suggests improvements.
Author: Pranay M
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from modules import (
    DemandForecaster, InventoryOptimizer, RoutePlanner,
    SupplierAnalyzer, RiskAssessor, CostAnalyzer,
    BottleneckDetector, SustainabilityChecker, ScenarioSimulator, ReportGenerator
)

console = Console()

def show_menu():
    table = Table(title="📦 Supply Chain Optimization", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Tool", style="green")
    table.add_column("Description", style="white")
    
    tools = [
        ("1", "Demand Forecaster", "Forecast product demand"),
        ("2", "Inventory Optimizer", "Optimize inventory levels"),
        ("3", "Route Planner", "Plan delivery routes"),
        ("4", "Supplier Analyzer", "Analyze suppliers"),
        ("5", "Risk Assessor", "Assess supply chain risks"),
        ("6", "Cost Analyzer", "Analyze costs"),
        ("7", "Bottleneck Detector", "Detect bottlenecks"),
        ("8", "Sustainability Checker", "Check sustainability"),
        ("9", "Scenario Simulator", "Simulate scenarios"),
        ("10", "Report Generator", "Generate report"),
        ("0", "Exit", "Exit")
    ]
    
    for opt, tool, desc in tools:
        table.add_row(opt, tool, desc)
    
    console.print(table)

def main():
    console.print(Panel.fit(
        "[bold cyan]📦 Supply Chain Optimization Assistant[/bold cyan]\n"
        "[dim]Powered by Llama[/dim]",
        border_style="cyan"
    ))
    
    demand = DemandForecaster()
    inventory = InventoryOptimizer()
    routes = RoutePlanner()
    suppliers = SupplierAnalyzer()
    risk = RiskAssessor()
    cost = CostAnalyzer()
    bottleneck = BottleneckDetector()
    sustainability = SustainabilityChecker()
    simulator = ScenarioSimulator()
    reporter = ReportGenerator()
    
    analyses = {}
    
    while True:
        show_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="1")
        
        if choice == "0":
            break
        
        try:
            if choice == "1":
                data = Prompt.ask("Historical demand data")
                analyses["demand"] = demand.forecast(data)
            elif choice == "2":
                data = Prompt.ask("Inventory data")
                analyses["inventory"] = inventory.optimize(data)
            elif choice == "3":
                origins = Prompt.ask("Origins")
                dests = Prompt.ask("Destinations")
                routes.plan(origins, dests)
            elif choice == "4":
                sups = Prompt.ask("Suppliers info")
                analyses["suppliers"] = suppliers.analyze(sups)
            elif choice == "5":
                chain = Prompt.ask("Supply chain overview")
                analyses["risk"] = risk.assess(chain)
            elif choice == "6":
                data = Prompt.ask("Cost data")
                analyses["cost"] = cost.analyze(data)
            elif choice == "7":
                data = Prompt.ask("Process data")
                analyses["bottleneck"] = bottleneck.detect(data)
            elif choice == "8":
                chain = Prompt.ask("Supply chain")
                analyses["sustainability"] = sustainability.check(chain)
            elif choice == "9":
                baseline = Prompt.ask("Baseline")
                scenario = Prompt.ask("Scenario")
                simulator.simulate(baseline, scenario)
            elif choice == "10":
                if analyses:
                    report = reporter.generate(analyses)
                    reporter.save(report)
                else:
                    console.print("[red]Run analyses first![/red]")
                
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
