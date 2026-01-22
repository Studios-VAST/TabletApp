import tkinter as tk
from ui.styles import Styles
from ui.keyboard import OnScreenKeyboard

class SettingsFrame(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_DARK)
        self.config = config_manager

        self.content = tk.Frame(self, bg=Styles.BG_DARK)
        self.content.pack(fill="both", expand=True, padx=50, pady=20)

        tk.Label(self.content, text="Settings", font=Styles.FONT_LARGE, bg=Styles.BG_DARK, fg=Styles.FG_LIGHT).pack(pady=10)

        # Form
        self.entries = {}
        self.create_field("City Name", "weather", "city_name")
        self.create_field("Latitude", "weather", "latitude")
        self.create_field("Longitude", "weather", "longitude")
        self.create_field("Calendar URL (ICS)", "calendar", "ics_url")
        self.create_field("Browser Command", "browser", "command")

        # Save Button
        tk.Button(self.content, text="Save Config", font=Styles.FONT_MEDIUM, bg=Styles.ACCENT_1, fg=Styles.BG_DARK,
                  command=self.save_settings).pack(pady=20)

        # Keyboard Container (Shared for all fields)
        self.kb_container = tk.Frame(self, bg=Styles.BG_PANEL)
        self.kb_container.pack(side="bottom", fill="x")
        self.osk = OnScreenKeyboard(self.kb_container, on_close=self.hide_keyboard)
        self.osk.pack(fill="x")
        self.kb_container.pack_forget()

        self.current_entry = None

    def create_field(self, label_text, section, key):
        row = tk.Frame(self.content, bg=Styles.BG_DARK)
        row.pack(fill="x", pady=5)

        tk.Label(row, text=label_text, width=20, anchor="e", font=Styles.FONT_MEDIUM, bg=Styles.BG_DARK, fg=Styles.FG_LIGHT).pack(side="left")

        val = self.config.get(section, key)
        entry = tk.Entry(row, font=Styles.FONT_MEDIUM)
        entry.insert(0, str(val))
        entry.pack(side="left", fill="x", expand=True, padx=10)

        # Bind focus to show keyboard
        entry.bind("<FocusIn>", lambda e: self.on_focus(entry))

        self.entries[(section, key)] = entry

    def on_focus(self, entry_widget):
        self.current_entry = entry_widget
        self.osk.set_target(entry_widget)
        self.kb_container.pack(side="bottom", fill="x")

    def hide_keyboard(self):
        self.kb_container.pack_forget()

    def save_settings(self):
        for (section, key), entry in self.entries.items():
            val = entry.get()

            # Type conversion for lat/lon
            if key in ["latitude", "longitude"]:
                try:
                    val = float(val)
                except ValueError:
                    pass # Keep as string if invalid, or handle error

            self.config.set(section, key, val)

        tk.messagebox.showinfo("Settings", "Configuration saved!")
        self.hide_keyboard()
