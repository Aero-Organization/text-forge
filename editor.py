# editor.py
import tkinter as tk
from tkinter import filedialog, messagebox
from file_manager import FileManager
from search import SearchEngine
from menus import MenuBar
from theme import apply_theme
from settings import THEME, SHORTCUTS

class TextEditor:
    def __init__(self, root):
        self.root = root
        self.file_mgr = FileManager()
        self.search_engine = None
        
        # Setup UI
        apply_theme(root)
        self._init_ui()
        self._init_bindings()
        
        # Initial State
        self.update_status_bar()
        self.root.title(f"TextForge - {self.file_mgr.get_filename()}")

    def _init_ui(self):
        # Main Text Area
        self.text_area = tk.Text(
            self.root, 
            wrap=tk.NONE, 
            undo=True, 
            maxundo=-1, # Unlimited undo
            insertwidth=2,
            borderwidth=0,
            highlightthickness=0
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        vsb = tk.Scrollbar(self.text_area, orient=tk.VERTICAL, command=self.text_area.yview)
        hsb = tk.Scrollbar(self.text_area, orient=tk.HORIZONTAL, command=self.text_area.xview)
        self.text_area.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)

        # Status Bar
        self.status_frame = tk.Frame(self.root, height=25, bg=THEME["status_bg"])
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_lbl = tk.Label(
            self.status_frame, 
            text="Ln 1  Col 1     UTF-8     INS     Ready", 
            anchor=tk.W, 
            padx=10,
            bg=THEME["status_bg"],
            fg=THEME["fg"],
            font=(THEME["font_family"], 9)
        )
        self.status_lbl.pack(fill=tk.X)

        # Initialize Search Engine after text area exists
        self.search_engine = SearchEngine(self.text_area)

        # Initialize Menu
        callbacks = {
            'new': self.new_file,
            'open': self.open_file,
            'save': self.save_file,
            'save_as': self.save_as_file,
            'exit': self.exit_app,
            'undo': lambda: self.text_area.edit_undo(),
            'redo': lambda: self.text_area.edit_redo(),
            'cut': lambda: self.text_area.event_generate("<<Cut>>"),
            'copy': lambda: self.text_area.event_generate("<<Copy>>"),
            'paste': lambda: self.text_area.event_generate("<<Paste>>"),
            'delete': lambda: self.text_area.delete("sel.first", "sel.last") if self.text_area.tag_ranges("sel") else None,
            'select_all': self.select_all,
            'find': lambda: self.search_engine.find(),
            'replace': lambda: self.search_engine.replace(),
            'about': lambda: None # Placeholder, handled in MenuBar directly usually or passed
        }
        # Fix about callback reference
        from dialogs import show_about
        callbacks['about'] = lambda: show_about(self.root)

        self.menu_bar = MenuBar(self.root, callbacks)

    def _init_bindings(self):
        # Update status bar on cursor move
        self.text_area.bind('<KeyRelease>', self.on_key_release)
        self.text_area.bind('<ButtonRelease-1>', self.on_key_release)
        
        # Bind Shortcuts
        self.root.bind(SHORTCUTS['new'], lambda e: self.new_file())
        self.root.bind(SHORTCUTS['open'], lambda e: self.open_file())
        self.root.bind(SHORTCUTS['save'], lambda e: self.save_file())
        self.root.bind(SHORTCUTS['save_as'], lambda e: self.save_as_file())
        self.root.bind(SHORTCUTS['exit'], lambda e: self.exit_app())
        self.root.bind(SHORTCUTS['find'], lambda e: self.search_engine.find())
        self.root.bind(SHORTCUTS['replace'], lambda e: self.search_engine.replace())
        self.root.bind(SHORTCUTS['select_all'], lambda e: self.select_all())
        
        # Prevent default Ctrl+V behavior conflict if we want custom handling, 
        # but standard Tkinter handles Ctrl+V/C/X well. We rely on event_generate in menu.

    def on_key_release(self, event=None):
        self.update_status_bar()
        self.file_mgr.is_modified = True
        self.update_title()

    def update_status_bar(self):
        line, col = self.text_area.index(tk.INSERT).split('.')
        mode = "INS" # Tkinter Text widget is always insert mode visually unless overwritten logic added
        status = "Modified" if self.file_mgr.is_modified else "Saved"
        
        text = f"Ln {line}  Col {col}     UTF-8     {mode}     {status}"
        self.status_lbl.config(text=text)

    def update_title(self):
        filename = self.file_mgr.get_filename()
        mod_star = "*" if self.file_mgr.is_modified else ""
        self.root.title(f"TextForge {mod_star} - {filename}")

    def new_file(self):
        if self.file_mgr.is_modified:
            if not self.ask_save_changes():
                return
        self.text_area.delete('1.0', tk.END)
        self.file_mgr.new_file()
        self.update_title()
        self.update_status_bar()

    def open_file(self):
        if self.file_mgr.is_modified:
            if not self.ask_save_changes():
                return
        
        filepath = filedialog.askopenfilename(
            title="Open File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if filepath:
            try:
                content = self.file_mgr.open_file(filepath)
                self.text_area.delete('1.0', tk.END)
                self.text_area.insert('1.0', content)
                self.update_title()
                self.update_status_bar()
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file: {e}")

    def save_file(self):
        if not self.file_mgr.get_full_path():
            self.save_as_file()
        else:
            content = self.text_area.get('1.0', tk.END)
            try:
                self.file_mgr.save_file(self.file_mgr.get_full_path(), content)
                self.update_status_bar()
                self.update_title()
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")

    def save_as_file(self):
        filepath = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if filepath:
            content = self.text_area.get('1.0', tk.END)
            try:
                self.file_mgr.save_file(filepath, content)
                self.update_title()
                self.update_status_bar()
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")

    def select_all(self):
        self.text_area.tag_add('sel', '1.0', tk.END)

    def ask_save_changes(self):
        result = messagebox.askyesnocancel("Save Changes", "Do you want to save changes?")
        if result is True:
            self.save_file()
            return not self.file_mgr.is_modified # Return True if saved successfully
        elif result is False:
            return True # Discard changes
        else:
            return False # Cancel

    def exit_app(self):
        if self.file_mgr.is_modified:
            if not self.ask_save_changes():
                return
        self.root.destroy()
