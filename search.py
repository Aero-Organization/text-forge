# search.py
import tkinter as tk
from tkinter import simpledialog

class SearchEngine:
    def __init__(self, text_widget):
        self.text_widget = text_widget
        self.last_search_term = ""

    def find(self, term=None):
        if not term:
            term = simpledialog.askstring("Find", "Search for:")
        
        if term:
            self.last_search_term = term
            
            # Remove previous 'found' tags from the entire document
            # Fix: Explicitly specify the range '1.0' to 'end'
            self.text_widget.tag_remove('found', '1.0', 'end')
            
            start = '1.0'
            found_any = False
            
            while True:
                pos = self.text_widget.search(term, start, stopindex=tk.END)
                if not pos:
                    break
                
                end_pos = f"{pos}+{len(term)}c"
                self.text_widget.tag_add('found', pos, end_pos)
                
                # If this is the first match, scroll to it
                if not found_any:
                    self.text_widget.see(pos)
                    found_any = True
                
                # Move start position forward to find next occurrence in loop
                # (Though currently we break after first for 'Find', 
                # this structure supports 'Find All' logic if expanded)
                start = end_pos 

            # Configure tag look
            self.text_widget.tag_config('found', background='#4EA3FF', foreground='#101010')
            return True
        return False

    def replace(self, find_term=None, replace_term=None):
        if not find_term:
            find_term = simpledialog.askstring("Replace", "Find:")
        if find_term:
            replace_term = simpledialog.askstring("Replace", "Replace with:")
            if replace_term is not None: # Allow empty string replacement
                content = self.text_widget.get('1.0', tk.END)
                new_content = content.replace(find_term, replace_term)
                self.text_widget.delete('1.0', tk.END)
                self.text_widget.insert('1.0', new_content)
