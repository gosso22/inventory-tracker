"""
Main CLI application for the inventory tracker
"""

import typer
from typing import Optional
from rich.console import Console

from .database import Database
from .models import InventoryItem
from .ui import InventoryUI
from .utils import validate_sku, validate_price, validate_quantity, format_currency


app = typer.Typer(
    name="inventory",
    help="📦 Beautiful CLI inventory tracker with Rich animations",
    no_args_is_help=True,
)

ui = InventoryUI()
db = Database()
console = Console()


@app.command()
def add(
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Item name"),
    quantity: Optional[int] = typer.Option(None, "--quantity", "-q", help="Item quantity"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Item price"),
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Item category"),
    sku: Optional[str] = typer.Option(None, "--sku", "-s", help="Item SKU"),
    location: Optional[str] = typer.Option(None, "--location", "-l", help="Item location"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="Item description"),
    interactive: bool = typer.Option(True, "--interactive/--no-interactive", "-i", help="Interactive mode")
):
    """Add a new inventory item"""
    
    ui.show_welcome()
    
    # Interactive mode - prompt for all fields
    if interactive:
        ui.console.print("📝 [bold]Add New Inventory Item[/bold]")
        ui.console.print()
        
        name = ui.prompt_for_input("Item name", name or "")
        if not name:
            ui.show_error("Item name is required")
            raise typer.Exit(1)
        
        description = ui.prompt_for_input("Description", description or "")
        quantity = ui.prompt_for_number("Quantity", quantity or 0)
        price = ui.prompt_for_float("Price", price or 0.0)
        category = ui.prompt_for_input("Category", category or "")
        sku = ui.prompt_for_input("SKU", sku or "")
        location = ui.prompt_for_input("Location", location or "")
    
    # Validation
    if not name:
        ui.show_error("Item name is required")
        raise typer.Exit(1)
    
    if quantity is not None and not validate_quantity(quantity):
        ui.show_error("Quantity must be between 0 and 999,999")
        raise typer.Exit(1)
    
    if price is not None and not validate_price(price):
        ui.show_error("Price must be between 0 and 999,999.99")
        raise typer.Exit(1)
    
    if sku is not None and sku and not validate_sku(sku):
        ui.show_error("SKU must be at least 3 characters and alphanumeric")
        raise typer.Exit(1)
    
    if not validate_quantity(quantity or 0):
        ui.show_error("Quantity must be between 0 and 999,999")
        raise typer.Exit(1)
    
    if not validate_price(price or 0.0):
        ui.show_error("Price must be between 0 and 999,999.99")
        raise typer.Exit(1)
    
    if not validate_sku(sku or ""):
        ui.show_error("SKU must be at least 3 characters and alphanumeric")
        raise typer.Exit(1)
    
    # Create and save item
    item = InventoryItem(
        name=name,
        description=description if description is not None else "",
        quantity=quantity if quantity is not None else 0,
        price=price if price is not None else 0.0,
        category=category if category is not None else "",
        sku=sku if sku is not None else "",
        location=location if location is not None else ""
    )
    
    try:
        saved_item = db.add_item(item)
        ui.show_success(f"Added '{saved_item.name}' to inventory (ID: {saved_item.id})")
        ui.show_item_details(saved_item)
    except Exception as e:
        ui.show_error(f"Failed to add item: {str(e)}")
        raise typer.Exit(1)


@app.command()
def list(
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Filter by category"),
    location: Optional[str] = typer.Option(None, "--location", "-l", help="Filter by location"),
    limit: Optional[int] = typer.Option(None, "--limit", help="Limit number of results"),
    stats: bool = typer.Option(False, "--stats", "-s", help="Show statistics")
):
    """List inventory items"""
    
    ui.show_welcome()
    
    # Show statistics if requested
    if stats:
        inventory_stats = db.get_stats()
        ui.show_stats(inventory_stats)
    
    # Get items
    items = db.search_items(category=category or "", location=location or "")
    
    # Apply limit if specified
    if limit and limit > 0:
        items = items[:limit]
    
    # Display items
    ui.show_items(items)
    
    # Show summary
    if items:
        total_value = sum(item.total_value for item in items)
        ui.console.print()
        ui.console.print(f"📊 Showing {len(items)} items, Total Value: {format_currency(total_value)}")


@app.command()
def search(
    query: str = typer.Argument(..., help="Search query"),
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Filter by category"),
    location: Optional[str] = typer.Option(None, "--location", "-l", help="Filter by location")
):
    """Search inventory items"""
    
    ui.show_welcome()
    
    # Perform search
    items = db.search_items(query=query, category=category or "", location=location or "")
    
    if not items:
        ui.show_info(f"No items found matching '{query}'")
        return
    
    # Show results
    ui.console.print(f"🔍 Found {len(items)} items matching '{query}'")
    ui.console.print()
    ui.show_items(items)


@app.command()
def update(
    item_id: int = typer.Argument(..., help="ID of item to update"),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="New name"),
    quantity: Optional[int] = typer.Option(None, "--quantity", "-q", help="New quantity"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="New price"),
    category: Optional[str] = typer.Option(None, "--category", "-c", help="New category"),
    sku: Optional[str] = typer.Option(None, "--sku", "-s", help="New SKU"),
    location: Optional[str] = typer.Option(None, "--location", "-l", help="New location"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="New description"),
    interactive: bool = typer.Option(False, "--interactive/--no-interactive", "-i", help="Interactive mode")
):
    """Update an existing inventory item"""
    
    ui.show_welcome()
    
    # Get existing item
    item = db.get_item(item_id)
    if not item:
        ui.show_error(f"Item with ID {item_id} not found")
        raise typer.Exit(1)
    
    ui.show_info(f"Updating item: {item.name}")
    
    # Interactive mode
    if interactive:
        ui.console.print("📝 [bold]Update Inventory Item[/bold]")
        ui.console.print("Press Enter to keep current values.")
        ui.console.print()
        
        name = ui.prompt_for_input(f"Item name [{item.name}]", name or item.name)
        description = ui.prompt_for_input(f"Description [{item.description or 'None'}]", description or item.description)
        quantity = ui.prompt_for_number(f"Quantity [{item.quantity}]", quantity if quantity is not None else item.quantity)
        price = ui.prompt_for_float(f"Price [{item.price}]", price if price is not None else item.price)
        category = ui.prompt_for_input(f"Category [{item.category or 'None'}]", category or item.category)
        sku = ui.prompt_for_input(f"SKU [{item.sku or 'None'}]", sku or item.sku)
        location = ui.prompt_for_input(f"Location [{item.location or 'None'}]", location or item.location)
    
    # Update fields that were provided
    if name is not None:
        item.name = name
    if description is not None:
        item.description = description
    if quantity is not None:
        if not validate_quantity(quantity):
            ui.show_error("Quantity must be between 0 and 999,999")
            raise typer.Exit(1)
        item.quantity = quantity
    if price is not None:
        if not validate_price(price):
            ui.show_error("Price must be between 0 and 999,999.99")
            raise typer.Exit(1)
        item.price = price
    if category is not None:
        item.category = category
    if sku is not None:
        if not validate_sku(sku):
            ui.show_error("SKU must be at least 3 characters and alphanumeric")
            raise typer.Exit(1)
        item.sku = sku
    if location is not None:
        item.location = location
    
    # Save updated item
    try:
        updated_item = db.update_item(item)
        if updated_item:
            ui.show_success(f"Updated '{updated_item.name}' (ID: {updated_item.id})")
            ui.show_item_details(updated_item)
        else:
            ui.show_error("Failed to update item")
            raise typer.Exit(1)
    except Exception as e:
        ui.show_error(f"Failed to update item: {str(e)}")
        raise typer.Exit(1)


@app.command()
def delete(
    item_id: int = typer.Argument(..., help="ID of item to delete"),
    confirm: bool = typer.Option(True, "--confirm/--no-confirm", help="Confirm before deletion")
):
    """Delete an inventory item"""
    
    ui.show_welcome()
    
    # Get existing item
    item = db.get_item(item_id)
    if not item:
        ui.show_error(f"Item with ID {item_id} not found")
        raise typer.Exit(1)
    
    # Show item details
    ui.show_item_details(item)
    
    # Confirm deletion
    if confirm:
        if not ui.confirm_action(f"Delete '{item.name}' (ID: {item.id})?"):
            ui.show_info("Deletion cancelled")
            return
    
    # Delete item
    try:
        if db.delete_item(item_id):
            ui.show_success(f"Deleted '{item.name}' (ID: {item.id})")
        else:
            ui.show_error("Failed to delete item")
            raise typer.Exit(1)
    except Exception as e:
        ui.show_error(f"Failed to delete item: {str(e)}")
        raise typer.Exit(1)


@app.command()
def show(
    item_id: int = typer.Argument(..., help="ID of item to show")
):
    """Show detailed information about an inventory item"""
    
    ui.show_welcome()
    
    item = db.get_item(item_id)
    if item:
        ui.show_item_details(item)
    else:
        ui.show_error(f"Item with ID {item_id} not found")


@app.command()
def categories():
    """List all categories"""
    
    ui.show_welcome()
    categories_list = db.get_categories()
    ui.show_categories_list(categories_list)


@app.command()
def locations():
    """List all locations"""
    
    ui.show_welcome()
    locations_list = db.get_locations()
    ui.show_locations_list(locations_list)


@app.command()
def stats():
    """Show inventory statistics"""
    
    ui.show_welcome()
    inventory_stats = db.get_stats()
    ui.show_stats(inventory_stats)


def main():
    """Main entry point"""
    app()


if __name__ == "__main__":
    main()