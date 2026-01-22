import tkinter as tk
from ui.styles import Styles

class Navbar(tk.Frame):
    def __init__(self, parent, on_navigate):
        super().__init__(parent, bg=Styles.BG_PANEL, height=80)
        self.pack_propagate(False)  # Fixed height
        self.on_navigate = on_navigate

        self.buttons = {}
        self.create_buttons()

    def create_buttons(self):
        # Navigation items: Label -> Callback Key
        nav_items = [
            ("HOME", "home"),
            ("RECIPES", "recipes"),
            ("SETTINGS", "settings")
        ]

        for text, key in nav_items:
            btn = tk.Button(
                self,
                text=text,
                font=Styles.FONT_MEDIUM,
                bg=Styles.BG_PANEL,
                fg=Styles.FG_LIGHT,
                activebackground=Styles.ACCENT_1,
                activeforeground=Styles.FG_LIGHT,
                relief="flat",
                command=lambda k=key: self.on_navigate(k)
            )
            btn.pack(side="left", fill="both", expand=True, padx=2, pady=2)
            self.buttons[key] = btn

    def set_active(self, active_key):
        for key, btn in self.buttons.items():
            if key == active_key:
                btn.configure(bg=Styles.ACCENT_1, fg=Styles.BG_DARK)
            else:
                btn.configure(bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
