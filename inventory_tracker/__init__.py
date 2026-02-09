"""
Inventory Tracker Package
"""

from .main import app
from .models import InventoryItem
from .database import Database
from .ui import InventoryUI

__version__ = "1.0.0"
__author__ = "Inventory Tracker Team"
__description__ = "Beautiful CLI inventory tracker with Rich animations"

__all__ = ["app", "InventoryItem", "Database", "InventoryUI"]