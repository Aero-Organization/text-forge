# dialogs.py
import tkinter as tk
from settings import APP_NAME, VERSION, BUILD_TYPE

def show_about(parent):
    dialog = tk.Toplevel(parent)
    dialog.title(f"About {APP_NAME}")
    dialog.geometry("300x150")
    dialog.resizable(False, False)
    dialog.transient(parent)
    dialog.grab_set()
    
    # Center dialog
    dialog.update_idletasks()
    x = parent.winfo_x() + (parent.winfo_width() // 2) - 150
    y = parent.winfo_y() + (parent.winfo_height() // 2) - 75
    dialog.geometry(f"+{x}+{y}")

    label_text = f"{APP_NAME}\n{VERSION} ({BUILD_TYPE})\n\nA lightweight, keyboard-first text editor.\nInspired by MS-DOS Editor."
    
    lbl = tk.Label(dialog, text=label_text, justify=tk.CENTER, pady=20)
    lbl.pack(fill=tk.BOTH, expand=True)
    
    btn = tk.Button(dialog, text="OK", command=dialog.destroy, width=10)
    btn.pack(pady=10)
