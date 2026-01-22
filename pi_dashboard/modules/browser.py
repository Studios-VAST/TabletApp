import tkinter as tk
import subprocess
from ui.styles import Styles
from ui.keyboard import OnScreenKeyboard

class BrowserFrame(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_DARK)
        self.config = config_manager

        # Center content
        self.content = tk.Frame(self, bg=Styles.BG_DARK)
        self.content.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(self.content, text="Web Launcher", font=Styles.FONT_LARGE, bg=Styles.BG_DARK, fg=Styles.FG_LIGHT).pack(pady=Styles.PADDING_LARGE)

        self.url_entry = tk.Entry(self.content, font=Styles.FONT_MEDIUM, width=40)
        self.url_entry.pack(pady=Styles.PADDING_MEDIUM)

        # Action Buttons
        btn_frame = tk.Frame(self.content, bg=Styles.BG_DARK)
        btn_frame.pack(pady=Styles.PADDING_MEDIUM)

        self.launch_btn = tk.Button(btn_frame, text="Launch Browser", font=Styles.FONT_MEDIUM,
                                    bg=Styles.ACCENT_2, fg=Styles.FG_LIGHT, command=self.launch)
        self.launch_btn.pack(side="left", padx=5)

        self.kb_btn = tk.Button(btn_frame, text="Show Keyboard", font=Styles.FONT_MEDIUM,
                                bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT, command=self.show_keyboard)
        self.kb_btn.pack(side="left", padx=5)

        # Keyboard Container
        self.kb_container = tk.Frame(self, bg=Styles.BG_PANEL)
        self.kb_container.pack(side="bottom", fill="x")
        self.osk = OnScreenKeyboard(self.kb_container, target_entry=self.url_entry, on_close=self.hide_keyboard)
        self.osk.pack(fill="x")
        self.kb_container.pack_forget() # Hidden by default

    def show_keyboard(self):
        self.kb_container.pack(side="bottom", fill="x")

    def hide_keyboard(self):
        self.kb_container.pack_forget()

    def launch(self):
        url = self.url_entry.get()
        if not url: return
        if not url.startswith("http"):
            url = "http://" + url

        cmd = self.config.get("browser", "command")

        try:
            subprocess.Popen([cmd, url])
            # We don't wait(), just launch
        except FileNotFoundError:
             tk.messagebox.showerror("Error", f"Browser command '{cmd}' not found.")
        except Exception as e:
             print(f"Failed to launch: {e}")
