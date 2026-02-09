"""
Database operations for the inventory tracker
"""

import sqlite3
import os
from typing import List, Optional, Dict, Any
from datetime import datetime

from .models import InventoryItem
from .config import COLORS


class Database:
    """Database handler for inventory items"""
    
    def __init__(self, db_path: Optional[str] = None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(__file__), "..", "data", "inventory.db")
        
        self.db_path = db_path
        self.ensure_database_exists()
        self.create_tables()
    
    def ensure_database_exists(self):
        """Ensure the database directory exists"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
    
    def get_connection(self) -> sqlite3.Connection:
        """Get a database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_tables(self):
        """Create database tables if they don't exist"""
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS inventory_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    description TEXT,
                    quantity INTEGER NOT NULL DEFAULT 0,
                    price REAL NOT NULL DEFAULT 0.0,
                    category TEXT,
                    sku TEXT UNIQUE,
                    location TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.commit()
    
    def add_item(self, item: InventoryItem) -> InventoryItem:
        """Add a new inventory item"""
        item.created_at = datetime.now()
        item.updated_at = datetime.now()
        
        with self.get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO inventory_items 
                (name, description, quantity, price, category, sku, location, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.name, item.description, item.quantity, item.price,
                item.category, item.sku, item.location,
                item.created_at.isoformat(), item.updated_at.isoformat()
            ))
            conn.commit()
            item.id = cursor.lastrowid
            return item
    
    def get_item(self, item_id: int) -> Optional[InventoryItem]:
        """Get an inventory item by ID"""
        with self.get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM inventory_items WHERE id = ?", 
                (item_id,)
            ).fetchone()
            
            if row:
                return InventoryItem.from_dict(dict(row))
            return None
    
    def get_all_items(self) -> List[InventoryItem]:
        """Get all inventory items"""
        with self.get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM inventory_items ORDER BY updated_at DESC"
            ).fetchall()
            return [InventoryItem.from_dict(dict(row)) for row in rows]
    
    def update_item(self, item: InventoryItem) -> Optional[InventoryItem]:
        """Update an inventory item"""
        if not item.id:
            return None
        
        item.updated_at = datetime.now()
        
        with self.get_connection() as conn:
            cursor = conn.execute("""
                UPDATE inventory_items 
                SET name = ?, description = ?, quantity = ?, price = ?, 
                    category = ?, sku = ?, location = ?, updated_at = ?
                WHERE id = ?
            """, (
                item.name, item.description, item.quantity, item.price,
                item.category, item.sku, item.location,
                item.updated_at.isoformat(), item.id
            ))
            conn.commit()
            
            if cursor.rowcount > 0:
                return item
            return None
    
    def delete_item(self, item_id: int) -> bool:
        """Delete an inventory item"""
        with self.get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM inventory_items WHERE id = ?", 
                (item_id,)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    def search_items(self, query: str = "", category: str = "", location: str = "") -> List[InventoryItem]:
        """Search inventory items"""
        sql = "SELECT * FROM inventory_items WHERE 1=1"
        params = []
        
        if query:
            sql += " AND (name LIKE ? OR description LIKE ? OR sku LIKE ?)"
            params.extend([f"%{query}%", f"%{query}%", f"%{query}%"])
        
        if category:
            sql += " AND category LIKE ?"
            params.append(f"%{category}%")
        
        if location:
            sql += " AND location LIKE ?"
            params.append(f"%{location}%")
        
        sql += " ORDER BY updated_at DESC"
        
        with self.get_connection() as conn:
            rows = conn.execute(sql, params).fetchall()
            return [InventoryItem.from_dict(dict(row)) for row in rows]
    
    def get_categories(self) -> List[str]:
        """Get all unique categories"""
        with self.get_connection() as conn:
            rows = conn.execute(
                "SELECT DISTINCT category FROM inventory_items WHERE category != '' ORDER BY category"
            ).fetchall()
            return [row[0] for row in rows]
    
    def get_locations(self) -> List[str]:
        """Get all unique locations"""
        with self.get_connection() as conn:
            rows = conn.execute(
                "SELECT DISTINCT location FROM inventory_items WHERE location != '' ORDER BY location"
            ).fetchall()
            return [row[0] for row in rows]
    
    def get_stats(self) -> Dict[str, Any]:
        """Get inventory statistics"""
        with self.get_connection() as conn:
            stats = {}
            
            # Total items
            stats['total_items'] = conn.execute(
                "SELECT COUNT(*) FROM inventory_items"
            ).fetchone()[0]
            
            # Total quantity
            stats['total_quantity'] = conn.execute(
                "SELECT SUM(quantity) FROM inventory_items"
            ).fetchone()[0] or 0
            
            # Total value
            stats['total_value'] = conn.execute(
                "SELECT SUM(quantity * price) FROM inventory_items"
            ).fetchone()[0] or 0
            
            # Low stock items (quantity < 10)
            stats['low_stock'] = conn.execute(
                "SELECT COUNT(*) FROM inventory_items WHERE quantity < 10"
            ).fetchone()[0]
            
            return stats