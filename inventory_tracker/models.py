"""
Inventory Data Models
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class InventoryItem:
    """Represents an inventory item"""
    id: Optional[int] = None
    name: str = ""
    description: str = ""
    quantity: int = 0
    price: float = 0.0
    category: str = ""
    sku: str = ""
    location: str = ""
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()

    @property
    def total_value(self) -> float:
        """Calculate total value of this item"""
        return self.quantity * self.price

    def to_dict(self) -> dict:
        """Convert to dictionary for database storage"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'quantity': self.quantity,
            'price': self.price,
            'category': self.category,
            'sku': self.sku,
            'location': self.location,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'InventoryItem':
        """Create from dictionary"""
        if 'created_at' in data and data['created_at']:
            data['created_at'] = datetime.fromisoformat(data['created_at'])
        if 'updated_at' in data and data['updated_at']:
            data['updated_at'] = datetime.fromisoformat(data['updated_at'])
        return cls(**data)