# menus.py
import tkinter as tk
from dialogs import show_about

class MenuBar(tk.Menu):
    def __init__(self, master, callbacks):
        super().__init__(master, bg="#202020", fg="#E6E6E6", activebackground="#4EA3FF", activeforeground="#FFFFFF")
        self.callbacks = callbacks
        
        self._create_file_menu()
        self._create_edit_menu()
        self._create_search_menu()
        self._create_help_menu()
        
        master.config(menu=self)

    def _create_file_menu(self):
        file_menu = tk.Menu(self, tearoff=0, bg="#202020", fg="#E6E6E6")
        file_menu.add_command(label="New", accelerator="Ctrl+N", command=self.callbacks['new'])
        file_menu.add_command(label="Open...", accelerator="Ctrl+O", command=self.callbacks['open'])
        file_menu.add_separator()
        file_menu.add_command(label="Save", accelerator="Ctrl+S", command=self.callbacks['save'])
        file_menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=self.callbacks['save_as'])
        file_menu.add_separator()
        file_menu.add_command(label="Exit", accelerator="Ctrl+Q", command=self.callbacks['exit'])
        self.add_cascade(label="File", menu=file_menu)

    def _create_edit_menu(self):
        edit_menu = tk.Menu(self, tearoff=0, bg="#202020", fg="#E6E6E6")
        edit_menu.add_command(label="Undo", accelerator="Ctrl+Z", command=self.callbacks['undo'])
        edit_menu.add_command(label="Redo", accelerator="Ctrl+Y", command=self.callbacks['redo'])
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", accelerator="Ctrl+X", command=self.callbacks['cut'])
        edit_menu.add_command(label="Copy", accelerator="Ctrl+C", command=self.callbacks['copy'])
        edit_menu.add_command(label="Paste", accelerator="Ctrl+V", command=self.callbacks['paste'])
        edit_menu.add_command(label="Delete", accelerator="Del", command=self.callbacks['delete'])
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", accelerator="Ctrl+A", command=self.callbacks['select_all'])
        self.add_cascade(label="Edit", menu=edit_menu)

    def _create_search_menu(self):
        search_menu = tk.Menu(self, tearoff=0, bg="#202020", fg="#E6E6E6")
        search_menu.add_command(label="Find...", accelerator="Ctrl+F", command=self.callbacks['find'])
        search_menu.add_command(label="Replace...", accelerator="Ctrl+H", command=self.callbacks['replace'])
        self.add_cascade(label="Search", menu=search_menu)

    def _create_help_menu(self):
        help_menu = tk.Menu(self, tearoff=0, bg="#202020", fg="#E6E6E6")
        help_menu.add_command(label="About TextForge", command=self.callbacks['about'])
        self.add_cascade(label="Help", menu=help_menu)
