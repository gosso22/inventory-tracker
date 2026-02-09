"""
Inventory Tracker Configuration
Inspired by opencode's clean design aesthetic
"""

from rich.style import Style

# Color scheme inspired by opencode
COLORS = {
    "primary": "#211E1E",      # Dark gray/black like opencode
    "secondary": "#4B4646",    # Medium gray
    "accent": "#B7B1B1",       # Light gray
    "light": "#F1ECEC",        # Very light gray
    "success": "#22C55E",      # Green for success
    "warning": "#F59E0B",      # Orange for warnings
    "error": "#EF4444",        # Red for errors
    "info": "#3B82F6",         # Blue for info
}

# Rich styles
STYLES = {
    "title": Style(color=COLORS["primary"], bold=True),
    "subtitle": Style(color=COLORS["secondary"], bold=True),
    "text": Style(color=COLORS["light"]),
    "accent": Style(color=COLORS["accent"]),
    "success": Style(color=COLORS["success"], bold=True),
    "warning": Style(color=COLORS["warning"], bold=True),
    "error": Style(color=COLORS["error"], bold=True),
    "info": Style(color=COLORS["info"], bold=True),
    "muted": Style(color=COLORS["secondary"], dim=True),
}

# Animation settings
ANIMATION_SPEED = 0.05
SPINNER_STYLE = "dots12"
PROGRESS_BAR_STYLE = "bar.complete"

def get_style(style_name: str) -> Style:
    """Get a style by name"""
    return STYLES.get(style_name, STYLES["text"])

# Table settings
TABLE_STYLE = {
    "show_lines": True,
    "padding": (0, 1),
}

# Panel settings
PANEL_STYLE = {
    "border_style": get_style("accent"),
    "title_align": "left",
    "padding": (1, 2),
}