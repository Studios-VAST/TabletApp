from ui.window import MainWindow
from config_manager import ConfigManager
from modules.weather_widget import WeatherWidget
from modules.calendar_widget import CalendarWidget
from modules.browser import BrowserFrame
from modules.settings import SettingsFrame
from ui.styles import Styles
import tkinter as tk

def main():
    config = ConfigManager()

    app = MainWindow()

    # 1. Home Scene (Weather + Calendar)
    class HomeFrame(tk.Frame):
        def __init__(self, parent):
            super().__init__(parent, bg=Styles.BG_DARK)

            # Left: Weather
            left = tk.Frame(self, bg=Styles.BG_PANEL)
            left.pack(side="left", fill="both", expand=True, padx=5, pady=5)
            WeatherWidget(left, config).pack(fill="both", expand=True)

            # Right: Calendar
            right = tk.Frame(self, bg=Styles.BG_PANEL)
            right.pack(side="right", fill="both", expand=True, padx=5, pady=5)
            CalendarWidget(right, config).pack(fill="both", expand=True)

    app.add_frame("home", HomeFrame)

    # 2. Recipes / Browser Scene
    app.add_frame("recipes", BrowserFrame, config_manager=config)

    # 3. Settings Scene
    app.add_frame("settings", SettingsFrame, config_manager=config)

    # Start
    app.start()

if __name__ == "__main__":
    main()
