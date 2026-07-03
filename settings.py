# settings.py

APP_NAME = "TextForge"
VERSION = "v0.0.1a"
BUILD_TYPE = "Alpha"

# Theme: Classic Dark
THEME = {
    "bg": "#101010",
    "fg": "#E6E6E6",
    "select_bg": "#2D6CDF",
    "select_fg": "#FFFFFF",
    "status_bg": "#1B1B1B",
    "menu_bg": "#202020",
    "menu_fg": "#E6E6E6",
    "accent": "#4EA3FF",
    "font_family": "Consolas",  # Or 'Courier New' for max compatibility
    "font_size": 12
}

# Key Mappings (Logical names to physical keys handled in shortcuts.py)
SHORTCUTS = {
    "new": "<Control-n>",
    "open": "<Control-o>",
    "save": "<Control-s>",
    "save_as": "<Control-Shift-S>",
    "undo": "<Control-z>",
    "redo": "<Control-y>",
    "find": "<Control-f>",
    "replace": "<Control-h>",
    "select_all": "<Control-a>",
    "exit": "<Control-q>",
}
