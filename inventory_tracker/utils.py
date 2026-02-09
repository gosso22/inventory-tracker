"""
Utility functions and animations for the inventory tracker
"""

import time
from typing import Iterator, Any
from rich.console import Console
from rich.live import Live
from rich.text import Text
from rich.spinner import Spinner
from rich.progress import Progress, SpinnerColumn, TextColumn


class Animations:
    """Animation utilities"""
    
    def __init__(self):
        self.console = Console()
    
    def typing_effect(self, text: str, speed: float = 0.05) -> Iterator[None]:
        """Create typing effect for text"""
        displayed = ""
        for char in text:
            displayed += char
            yield
            time.sleep(speed)
    
    def pulse_text(self, text: str, duration: float = 2.0) -> Iterator[Text]:
        """Create pulsing text animation"""
        start_time = time.time()
        while time.time() - start_time < duration:
            progress = (time.time() - start_time) / duration
            opacity = int(128 + 127 * (0.5 + 0.5 * time.time() * 2))
            yield Text(text, style=f"rgb({opacity},{opacity},{opacity})")
            time.sleep(0.05)
    
    def show_loading_spinner(self, message: str = "Loading...") -> None:
        """Show a loading spinner"""
        spinner = Spinner("dots12", text=message)
        with Live(spinner, console=self.console, transient=True):
            # This would need to be updated from outside
            time.sleep(2)  # Placeholder
    
    def animated_transition(self, from_text: str, to_text: str, steps: int = 10):
        """Create animated transition between two texts"""
        for i in range(steps + 1):
            progress = i / steps
            # Simple fade transition
            if progress < 0.5:
                text = from_text
                opacity = 1 - (progress * 2)
            else:
                text = to_text
                opacity = (progress - 0.5) * 2
            
            yield Text(text, style=f"rgb({int(255*opacity)},{int(255*opacity)},{int(255*opacity)})")
            time.sleep(0.05)


def format_currency(amount: float) -> str:
    """Format currency with proper styling"""
    return f"${amount:,.2f}"


def truncate_text(text: str, max_length: int = 50) -> str:
    """Truncate text to specified length"""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def get_stock_status(quantity: int) -> tuple[str, str]:
    """Get stock status with appropriate styling"""
    if quantity < 5:
        return "⚠️  Low", "error"
    elif quantity < 20:
        return "📊 Medium", "warning"
    else:
        return "✅ In Stock", "success"


def validate_sku(sku: str) -> bool:
    """Validate SKU format"""
    if not sku or (hasattr(sku, 'strip') and sku.strip() == ""):
        return True  # SKU is optional
    return len(sku) >= 3 and sku.replace("-", "").replace("_", "").isalnum()


def validate_price(price: float) -> bool:
    """Validate price is reasonable"""
    return price >= 0 and price <= 999999.99


def validate_quantity(quantity: int) -> bool:
    """Validate quantity is reasonable"""
    return quantity >= 0 and quantity <= 999999