# main.py
import tkinter as tk
from editor import TextEditor
from settings import APP_NAME, VERSION

def main():
    root = tk.Tk()
    root.title(f"{APP_NAME} {VERSION}")
    root.geometry("800x600")
    
    # Set icon if available (commented out as assets might not exist yet)
    # try:
    #     root.iconbitmap('assets/icon.ico')
    # except:
    #     pass

    app = TextEditor(root)
    
    # Start loop
    root.mainloop()

if __name__ == "__main__":
    main()
