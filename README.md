# 📦 Inventory Tracker

A beautiful CLI inventory management application with Rich animations and professional design, inspired by opencode's clean aesthetic.

![Inventory Tracker Demo](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Rich](https://img.shields.io/badge/Rich-14.0+-orange.svg)

## ✨ Features

- 🎨 **Beautiful Rich UI** - Professional tables, panels, and animations
- 📊 **Real-time Statistics** - Track inventory value, quantities, and stock levels
- 🔍 **Advanced Search** - Search by name, description, SKU, category, or location
- 🏷️ **Smart Filtering** - Filter by category, location, or stock levels
- 💾 **SQLite Database** - Lightweight, reliable data persistence
- ⚡ **Fast CLI** - Built with Typer for efficient command-line interface
- 🎯 **Interactive Mode** - Guided prompts for easy data entry
- 📈 **Color-coded Status** - Visual indicators for low stock, normal stock, etc.

## 🚀 Quick Start

### Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd inventory-tracker
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### First Use

```bash
# Make the script executable
chmod +x inventory.py

# Run help to see all commands
./inventory.py --help

# Add your first item
./inventory.py add --interactive

# List all items with statistics
./inventory.py list --stats
```

## 📋 Commands Reference

### 🆕 Add Items

**Interactive Mode (Recommended):**
```bash
./inventory.py add --interactive
```

**Command Line Mode:**
```bash
./inventory.py add --name "Product Name" --quantity 10 --price 29.99 --category "Electronics" --sku "PRD-001" --location "Warehouse A" --description "Product description"
```

### 📊 List Items

```bash
# List all items
./inventory.py list

# List with statistics
./inventory.py list --stats

# Filter by category
./inventory.py list --category "Electronics"

# Filter by location
./inventory.py list --location "Warehouse A"

# Limit results
./inventory.py list --limit 10
```

### 🔍 Search Items

```bash
# Search by name/description/SKU
./inventory.py search "laptop"

# Search with filters
./inventory.py search "mouse" --category "Electronics" --location "Warehouse B"
```

### ✏️ Update Items

```bash
# Update specific fields
./inventory.py update 1 --quantity 25 --price 34.99

# Interactive update
./inventory.py update 1 --interactive
```

### 🗑️ Delete Items

```bash
# Delete with confirmation
./inventory.py delete 1

# Delete without confirmation
./inventory.py delete 1 --no-confirm
```

### 📈 View Details

```bash
# Show detailed item information
./inventory.py show 1
```

### 📂 Management

```bash
# List all categories
./inventory.py categories

# List all locations
./inventory.py locations

# Show inventory statistics
./inventory.py stats
```

## 🎨 Design Features

### Beautiful Tables
- Clean borders and formatting
- Color-coded stock levels
- Sortable columns
- Alternating row colors

### Smart Status Indicators
- 🔴 **Low Stock**: < 5 items (Error)
- 🟡 **Medium Stock**: 5-19 items (Warning)
- 🟢 **In Stock**: 20+ items (Success)

### Professional UI Elements
- Welcome panels with branding
- Success/warning/error notifications
- Progress indicators for operations
- Interactive prompts with defaults

## 🗄️ Data Model

Each inventory item includes:
- **ID**: Unique identifier
- **Name**: Item name (required)
- **Description**: Detailed description
- **Quantity**: Current stock level
- **Price**: Unit price
- **Category**: Item category
- **SKU**: Stock Keeping Unit
- **Location**: Storage location
- **Created/Updated**: Timestamps

## 🏗️ Architecture

```
inventory_tracker/
├── __init__.py          # Package initialization
├── main.py              # CLI commands and entry point
├── models.py            # Data models (InventoryItem)
├── database.py          # SQLite database operations
├── ui.py                # Rich UI components
├── utils.py             # Utilities and animations
└── config.py            # Configuration and styling
```

### Key Technologies

- **Rich**: Beautiful terminal output and animations
- **Typer**: Modern CLI framework
- **SQLite**: Lightweight database
- **Python 3.8+**: Core language

## 🔧 Configuration

The application uses a beautiful color scheme inspired by opencode:

- **Primary**: Dark gray/black
- **Secondary**: Medium gray  
- **Accent**: Light gray
- **Success**: Green
- **Warning**: Orange
- **Error**: Red
- **Info**: Blue

## 📝 Examples

### Adding Multiple Items
```bash
# Add electronics
./inventory.py add --name "Laptop" --quantity 5 --price 999.99 --category "Electronics" --sku "LAP-001"
./inventory.py add --name "Mouse" --quantity 25 --price 29.99 --category "Electronics" --sku "MOU-001"

# Add office supplies
./inventory.py add --name "Notebook" --quantity 100 --price 2.99 --category "Office" --sku "NB-001"
```

### Monitoring Low Stock
```bash
# View statistics to check low stock items
./inventory.py stats

# List items in specific category to check stock levels
./inventory.py list --category "Electronics"
```

### Search and Filter
```bash
# Find all items in Warehouse A
./inventory.py list --location "Warehouse A"

# Search for specific items
./inventory.py search "laptop" --category "Electronics"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙋‍♂️ Support

If you encounter any issues or have suggestions:

1. Check this README for common solutions
2. Search existing issues
3. Create a new issue with detailed information
4. Include error messages and system information

## 🚀 Future Enhancements

- [ ] Data export/import (CSV, JSON)
- [ ] Configuration system for themes
- [ ] Batch operations
- [ ] Inventory alerts
- [ ] Reporting and analytics
- [ ] Web interface
- [ ] API endpoints
- [ ] Multi-user support

---

**Built with ❤️ using Rich, Typer, and Python**