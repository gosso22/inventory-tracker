"""
Rich UI components and styling for the inventory tracker
"""

from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeRemainingColumn
from rich.live import Live
from rich.text import Text
from rich.layout import Layout
from rich.align import Align
from rich.columns import Columns
from rich.rule import Rule

from .models import InventoryItem
from .config import get_style, COLORS, TABLE_STYLE, PANEL_STYLE


class InventoryUI:
    """UI components for the inventory tracker"""
    
    def __init__(self):
        self.console = Console()
    
    def show_welcome(self):
        """Show welcome screen with animation"""
        welcome_text = Text("📦 Inventory Tracker", style=get_style("title"))
        subtitle = Text("Beautiful CLI inventory management", style=get_style("muted"))
        
        panel = Panel(
            Align.center(subtitle),
            title=welcome_text,
            **PANEL_STYLE
        )
        
        self.console.print(panel)
        self.console.print()
    
    def show_loading(self, message: str = "Loading..."):
        """Show animated loading message"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            task = progress.add_task(message, total=None)
            yield progress
            progress.update(task, completed=1)
    
    def show_success(self, message: str):
        """Show success message"""
        self.console.print(Panel(
            Text(f"✅ {message}", style=get_style("success")),
            border_style=get_style("success"),
            padding=(0, 1)
        ))
    
    def show_error(self, message: str):
        """Show error message"""
        self.console.print(Panel(
            Text(f"❌ {message}", style=get_style("error")),
            border_style=get_style("error"),
            padding=(0, 1)
        ))
    
    def show_warning(self, message: str):
        """Show warning message"""
        self.console.print(Panel(
            Text(f"⚠️  {message}", style=get_style("warning")),
            border_style=get_style("warning"),
            padding=(0, 1)
        ))
    
    def show_info(self, message: str):
        """Show info message"""
        self.console.print(Panel(
            Text(f"ℹ️  {message}", style=get_style("info")),
            border_style=get_style("info"),
            padding=(0, 1)
        ))
    
    def create_items_table(self, items: List[InventoryItem], title: str = "Inventory Items") -> Table:
        """Create a table with inventory items"""
        table = Table(
            title=title, 
            show_lines=TABLE_STYLE["show_lines"],
            padding=TABLE_STYLE["padding"]
        )
        
        # Add columns
        table.add_column("ID", style=get_style("muted"), width=4)
        table.add_column("Name", style=get_style("text"))
        table.add_column("Category", style=get_style("muted"))
        table.add_column("Quantity", justify="right", style=get_style("text"))
        table.add_column("Price", justify="right", style=get_style("text"))
        table.add_column("Total Value", justify="right", style=get_style("accent"))
        table.add_column("Location", style=get_style("muted"))
        table.add_column("SKU", style=get_style("muted"))
        
        # Add rows
        for item in items:
            # Color code quantity based on stock level
            quantity_style = get_style("text")
            if item.quantity < 5:
                quantity_style = get_style("error")
            elif item.quantity < 20:
                quantity_style = get_style("warning")
            
            table.add_row(
                str(item.id),
                item.name or "N/A",
                item.category or "N/A",
                Text(str(item.quantity), style=quantity_style),
                f"${item.price:.2f}",
                f"${item.total_value:.2f}",
                item.location or "N/A",
                item.sku or "N/A"
            )
        
        return table
    
    def show_items(self, items: List[InventoryItem]):
        """Display inventory items in a beautiful table"""
        if not items:
            self.show_info("No inventory items found.")
            return
        
        table = self.create_items_table(items)
        self.console.print(table)
    
    def show_stats(self, stats: dict):
        """Display inventory statistics"""
        stats_table = Table(
            title="📊 Inventory Statistics",
            show_lines=TABLE_STYLE["show_lines"],
            padding=TABLE_STYLE["padding"]
        )
        stats_table.add_column("Metric", style=get_style("text"))
        stats_table.add_column("Value", style=get_style("accent"))
        
        stats_table.add_row("Total Items", str(stats.get('total_items', 0)))
        stats_table.add_row("Total Quantity", str(stats.get('total_quantity', 0)))
        stats_table.add_row("Total Value", f"${stats.get('total_value', 0):.2f}")
        stats_table.add_row("Low Stock Items", str(stats.get('low_stock', 0)))
        
        self.console.print(stats_table)
        self.console.print()
    
    def show_item_details(self, item: InventoryItem):
        """Show detailed view of a single item"""
        if not item:
            self.show_error("Item not found.")
            return
        
        details_table = Table(
            title=f"📦 {item.name}",
            show_lines=TABLE_STYLE["show_lines"],
            padding=TABLE_STYLE["padding"]
        )
        details_table.add_column("Property", style=get_style("text"))
        details_table.add_column("Value", style=get_style("accent"))
        
        details_table.add_row("ID", str(item.id))
        details_table.add_row("Name", item.name)
        details_table.add_row("Description", item.description or "N/A")
        details_table.add_row("SKU", item.sku or "N/A")
        details_table.add_row("Category", item.category or "N/A")
        details_table.add_row("Location", item.location or "N/A")
        details_table.add_row("Quantity", str(item.quantity))
        details_table.add_row("Price", f"${item.price:.2f}")
        details_table.add_row("Total Value", f"${item.total_value:.2f}")
        details_table.add_row("Created", item.created_at.strftime("%Y-%m-%d %H:%M") if item.created_at else "N/A")
        details_table.add_row("Updated", item.updated_at.strftime("%Y-%m-%d %H:%M") if item.updated_at else "N/A")
        
        self.console.print(details_table)
    
    def show_categories_list(self, categories: List[str]):
        """Show list of categories"""
        if not categories:
            self.show_info("No categories found.")
            return
        
        table = Table(
            title="📂 Categories",
            show_lines=TABLE_STYLE["show_lines"],
            padding=TABLE_STYLE["padding"]
        )
        table.add_column("Category", style=get_style("text"))
        
        for category in categories:
            table.add_row(category)
        
        self.console.print(table)
    
    def show_locations_list(self, locations: List[str]):
        """Show list of locations"""
        if not locations:
            self.show_info("No locations found.")
            return
        
        table = Table(
            title="📍 Locations",
            show_lines=TABLE_STYLE["show_lines"],
            padding=TABLE_STYLE["padding"]
        )
        table.add_column("Location", style=get_style("text"))
        
        for location in locations:
            table.add_row(location)
        
        self.console.print(table)
    
    def prompt_for_input(self, prompt: str, default: str = "") -> str:
        """Prompt user for input with rich styling"""
        styled_prompt = Text(prompt, style=get_style("info"))
        if default:
            styled_prompt.append(f" [{default}]", style=get_style("muted"))
        
        self.console.print(styled_prompt, end=" ")
        try:
            user_input = input().strip()
            return user_input if user_input else default
        except (EOFError, KeyboardInterrupt):
            return default
    
    def prompt_for_number(self, prompt: str, default: int = 0) -> int:
        """Prompt user for number input"""
        while True:
            try:
                value_str = self.prompt_for_input(prompt, str(default))
                return int(value_str) if value_str else default
            except ValueError:
                self.show_error("Please enter a valid number.")
    
    def prompt_for_float(self, prompt: str, default: float = 0.0) -> float:
        """Prompt user for float input"""
        while True:
            try:
                value_str = self.prompt_for_input(prompt, str(default))
                return float(value_str) if value_str else default
            except ValueError:
                self.show_error("Please enter a valid number.")
    
    def confirm_action(self, prompt: str = "Are you sure?") -> bool:
        """Ask for user confirmation"""
        response = self.prompt_for_input(f"{prompt} (y/N)", "n").lower()
        return response in ['y', 'yes']
    
    def show_progress(self, items: List[str], description: str = "Processing"):
        """Show progress bar for a list of items"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            TimeRemainingColumn(),
        ) as progress:
            task = progress.add_task(description, total=len(items))
            
            for item in items:
                yield item
                progress.update(task, advance=1)