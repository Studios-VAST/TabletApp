import tkinter as tk
from ui.styles import Styles

class OnScreenKeyboard(tk.Frame):
    def __init__(self, parent, target_entry=None, on_close=None):
        super().__init__(parent, bg=Styles.BG_PANEL)
        self.target_entry = target_entry
        self.on_close = on_close

        self.create_keys()

    def set_target(self, entry_widget):
        self.target_entry = entry_widget

    def create_keys(self):
        keys = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', 'Back'],
            ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p'],
            ['a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l'],
            ['z', 'x', 'c', 'v', 'b', 'n', 'm', '.', '/', 'Space'],
            ['Close']
        ]

        for r, row in enumerate(keys):
            row_frame = tk.Frame(self, bg=Styles.BG_PANEL)
            row_frame.pack(side="top", fill="both", expand=True)
            for key in row:
                if key == 'Space':
                    btn = tk.Button(row_frame, text="Space", font=Styles.FONT_MEDIUM,
                                    command=lambda: self.press(' '), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT)
                    btn.pack(side="left", fill="both", expand=True, padx=2, pady=2, ipadx=40)
                elif key == 'Back':
                    btn = tk.Button(row_frame, text="⌫", font=Styles.FONT_MEDIUM,
                                    command=self.backspace, bg=Styles.ACCENT_3, fg=Styles.FG_LIGHT)
                    btn.pack(side="left", fill="both", expand=True, padx=2, pady=2)
                elif key == 'Close':
                     btn = tk.Button(row_frame, text="Hide Keyboard", font=Styles.FONT_MEDIUM,
                                    command=self.close, bg=Styles.ACCENT_2, fg=Styles.FG_LIGHT)
                     btn.pack(side="bottom", fill="x", expand=True, padx=2, pady=2)
                else:
                    btn = tk.Button(row_frame, text=key, font=Styles.FONT_MEDIUM,
                                    command=lambda k=key: self.press(k), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT)
                    btn.pack(side="left", fill="both", expand=True, padx=2, pady=2)

    def press(self, key):
        if self.target_entry:
            self.target_entry.insert(tk.INSERT, key)

    def backspace(self):
        if self.target_entry:
            # Delete one character before cursor
            try:
                # get current cursor position
                pos = self.target_entry.index(tk.INSERT)
                if pos > 0: # integer comparison? tk returns int? No, usually int or 'x.y'.
                    # Entry index is integer
                    self.target_entry.delete(pos-1, pos)
            except Exception:
                # Fallback if index handling fails
                current = self.target_entry.get()
                if current:
                    self.target_entry.delete(len(current)-1, tk.END)

    def close(self):
        if self.on_close:
            self.on_close()
        else:
            self.pack_forget()
