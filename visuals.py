from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.live import Live
import os

class BridgeRenderer:
    def __init__(self):
        # Clear the terminal once to remove any residual scrolling
        os.system('cls' if os.name == 'nt' else 'clear')
        
        self.layout = Layout()
        self.layout.split_row(
            Layout(name="radar", ratio=2),
            Layout(name="dash", ratio=1)
        )
        # screen=True forces full-screen mode
        self.live = Live(self.layout, refresh_per_second=10, screen=True)
        self.live.start()

    def render(self, state, data, radar_grid):
        self.layout["radar"].update(Panel(radar_grid, title="[green]RADAR VIEW"))
        
        table = Table(expand=True)
        table.add_column("System", style="cyan")
        table.add_column("Value", style="magenta")
        for k, v in data.items():
            table.add_row(k, v)
        
        self.layout["dash"].update(Panel(table, title=f"SYSTEM: {state.name}"))