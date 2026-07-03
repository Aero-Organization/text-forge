# theme.py
import tkinter as tk
from settings import THEME

def apply_theme(root):
    """Apply the Classic Dark theme to the root window and default widgets."""
    root.configure(bg=THEME["bg"])
    
    # Configure Text Widget
    root.option_add("*Text.Background", THEME["bg"])
    root.option_add("*Text.Foreground", THEME["fg"])
    root.option_add("*Text.InsertBackground", THEME["fg"])
    root.option_add("*Text.SelectBackground", THEME["select_bg"])
    root.option_add("*Text.SelectForeground", THEME["select_fg"])
    root.option_add("*Text.Font", f"{THEME['font_family']} {THEME['font_size']}")
    root.option_add("*Text.PadX", 5)
    root.option_add("*Text.PadY", 5)

    # Configure Menu
    root.option_add("*Menu.Background", THEME["menu_bg"])
    root.option_add("*Menu.Foreground", THEME["menu_fg"])
    root.option_add("*Menu.ActiveBackground", THEME["accent"])
    root.option_add("*Menu.ActiveForeground", "#FFFFFF")
    
    # Configure Dialogs (Toplevel)
    root.option_add("*Toplevel.Background", THEME["bg"])
    root.option_add("*Label.Background", THEME["bg"])
    root.option_add("*Label.Foreground", THEME["fg"])
    root.option_add("*Entry.Background", "#202020")
    root.option_add("*Entry.Foreground", THEME["fg"])
    root.option_add("*Button.Background", THEME["menu_bg"])
    root.option_add("*Button.Foreground", THEME["fg"])
