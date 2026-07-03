# file_manager.py
import os

class FileManager:
    def __init__(self):
        self.current_file = None
        self.is_modified = False

    def new_file(self):
        self.current_file = None
        self.is_modified = False
        return ""

    def open_file(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            self.current_file = filepath
            self.is_modified = False
            return content
        except Exception as e:
            raise e

    def save_file(self, filepath, content):
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            self.current_file = filepath
            self.is_modified = False
            return True
        except Exception as e:
            raise e

    def get_filename(self):
        if self.current_file:
            return os.path.basename(self.current_file)
        return "Untitled.txt"
    
    def get_full_path(self):
        return self.current_file
