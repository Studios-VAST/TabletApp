import tkinter as tk
from ui.styles import Styles
from modules.weather_widget import WeatherWidget
from modules.calendar_widget import CalendarWidget

class HomeFrame(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_DARK)
        self.config = config_manager

        # Grid Configuration: 2 columns equal width
        self.columnconfigure(0, weight=1, uniform="group1") # Left: Weather
        self.columnconfigure(1, weight=1, uniform="group1") # Right: Calendar
        self.rowconfigure(0, weight=1)

        # Container Frames
        self.left_container = tk.Frame(self, bg=Styles.BG_DARK)
        self.left_container.grid(row=0, column=0, sticky="nsew", padx=Styles.PADDING_MEDIUM, pady=Styles.PADDING_MEDIUM)

        self.right_container = tk.Frame(self, bg=Styles.BG_DARK)
        self.right_container.grid(row=0, column=1, sticky="nsew", padx=Styles.PADDING_MEDIUM, pady=Styles.PADDING_MEDIUM)

        # Instantiate Widgets
        # Weather takes the left side
        self.weather_widget = WeatherWidget(self.left_container, self.config)
        self.weather_widget.pack(fill="both", expand=True)

        # Calendar takes the right side
        self.calendar_widget = CalendarWidget(self.right_container, self.config)
        self.calendar_widget.pack(fill="both", expand=True)

    def on_show(self):
        # Refresh widgets if needed when frame is shown
        pass
