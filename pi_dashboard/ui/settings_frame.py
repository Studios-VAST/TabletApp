import tkinter as tk
from ui.styles import Styles

class SettingsFrame(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_DARK)
        self.config = config_manager

        # Header
        tk.Label(self, text="Settings", font=("Helvetica", 32, "bold"), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT).pack(pady=30)

        # Container
        self.form_frame = tk.Frame(self, bg=Styles.BG_DARK)
        self.form_frame.pack(fill="both", expand=True, padx=50)

        # Weather Settings
        self.create_section_label("Weather")
        self.city_entry = self.create_field("City Name:", "weather", "city_name")
        self.lat_entry = self.create_field("Latitude:", "weather", "latitude")
        self.lon_entry = self.create_field("Longitude:", "weather", "longitude")

        # Calendar Settings
        self.create_section_label("Calendar")
        self.ics_entry = self.create_field("ICS URL:", "calendar", "ics_url")

        # Save Button
        tk.Button(self, text="SAVE SETTINGS", font=("Helvetica", 20, "bold"),
                  bg=Styles.ACCENT_1, fg=Styles.BG_DARK,
                  command=self.save_settings).pack(pady=40)

        self.status_label = tk.Label(self, text="", font=Styles.FONT_MEDIUM, bg=Styles.BG_DARK, fg=Styles.ACCENT_2)
        self.status_label.pack()

    def create_section_label(self, text):
        tk.Label(self.form_frame, text=text, font=("Helvetica", 24, "bold"), bg=Styles.BG_DARK, fg=Styles.ACCENT_2).pack(anchor="w", pady=(20, 10))

    def create_field(self, label_text, section, key):
        frame = tk.Frame(self.form_frame, bg=Styles.BG_DARK)
        frame.pack(fill="x", pady=5)

        tk.Label(frame, text=label_text, font=Styles.FONT_MEDIUM, bg=Styles.BG_DARK, fg=Styles.FG_LIGHT, width=15, anchor="w").pack(side="left")

        val = self.config.get(section, key)
        entry = tk.Entry(frame, font=Styles.FONT_MEDIUM, bg="#333", fg="white", insertbackground="white")
        entry.pack(side="left", fill="x", expand=True)
        entry.insert(0, str(val))

        return entry

    def save_settings(self):
        # Update Config Object
        self.config.config["weather"]["city_name"] = self.city_entry.get()
        try:
            self.config.config["weather"]["latitude"] = float(self.lat_entry.get())
            self.config.config["weather"]["longitude"] = float(self.lon_entry.get())
        except ValueError:
            self.status_label.config(text="Error: Lat/Lon must be numbers", fg=Styles.ACCENT_3)
            return

        self.config.config["calendar"]["ics_url"] = self.ics_entry.get()

        # Save to file
        self.config.save_config()
        self.status_label.config(text="Settings Saved! Restart to apply changes.", fg=Styles.ACCENT_1)
