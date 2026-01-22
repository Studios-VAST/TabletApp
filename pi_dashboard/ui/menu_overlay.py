import tkinter as tk
from ui.styles import Styles

class MenuOverlay(tk.Frame):
    def __init__(self, parent, on_navigate, on_close):
        super().__init__(parent, bg=Styles.BG_PANEL, highlightthickness=1, highlightbackground=Styles.FG_LIGHT)
        self.on_navigate = on_navigate
        self.on_close = on_close

        # Title / Header
        header = tk.Frame(self, bg=Styles.BG_PANEL)
        header.pack(fill="x", pady=Styles.PADDING_MEDIUM, padx=Styles.PADDING_MEDIUM)

        tk.Label(
            header,
            text="MENU",
            font=Styles.FONT_LARGE,
            bg=Styles.BG_PANEL,
            fg=Styles.FG_LIGHT
        ).pack(side="left")

        # Close Button (X)
        tk.Button(
            header,
            text="✕",
            font=Styles.FONT_MEDIUM,
            bg=Styles.BG_PANEL,
            fg=Styles.ACCENT_3,
            relief="flat",
            command=self.on_close
        ).pack(side="right")

        # Divider
        tk.Frame(self, height=2, bg=Styles.FG_LIGHT).pack(fill="x", pady=5)

        # Navigation Buttons
        self.add_nav_button("Home", "home")
        self.add_nav_button("Recipes", "recipes")
        self.add_nav_button("Settings", "settings")

        # Add Quit button for convenience
        tk.Frame(self, height=20, bg=Styles.BG_PANEL).pack() # Spacer
        self.add_nav_button("Exit App", "exit", color=Styles.ACCENT_3)

    def add_nav_button(self, text, scene_key, color=Styles.FG_LIGHT):
        btn = tk.Button(
            self,
            text=text,
            font=Styles.FONT_MEDIUM,
            bg=Styles.BG_PANEL,
            fg=color,
            activebackground=Styles.ACCENT_1,
            activeforeground=Styles.BG_DARK,
            relief="flat",
            anchor="w",
            padx=Styles.PADDING_LARGE,
            command=lambda: self.handle_click(scene_key)
        )
        btn.pack(fill="x", pady=2)

    def handle_click(self, key):
        if key == "exit":
            self.master.quit()
        else:
            self.on_navigate(key)
            self.on_close()
