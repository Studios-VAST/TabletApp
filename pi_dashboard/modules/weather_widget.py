import tkinter as tk
from ui.styles import Styles
from modules.weather import WeatherService
import threading
import time

class WeatherWidget(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_PANEL)
        self.config = config_manager
        self.weather_service = None

        # UI Elements
        self.city_label = tk.Label(self, text="Loading...", font=Styles.FONT_LARGE, bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
        self.city_label.pack(pady=Styles.PADDING_MEDIUM)

        self.temp_label = tk.Label(self, text="--°C", font=("Helvetica", 64, "bold"), bg=Styles.BG_PANEL, fg=Styles.ACCENT_2)
        self.temp_label.pack()

        self.desc_label = tk.Label(self, text="", font=Styles.FONT_MEDIUM, bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
        self.desc_label.pack(pady=Styles.PADDING_SMALL)

        self.forecast_frame = tk.Frame(self, bg=Styles.BG_PANEL)
        self.forecast_frame.pack(fill="x", pady=Styles.PADDING_LARGE, padx=Styles.PADDING_LARGE)

        # Start update loop
        self.after(1000, self.update_weather)

    def update_weather(self):
        # Re-init service if config changed
        lat = self.config.get("weather", "latitude")
        lon = self.config.get("weather", "longitude")
        city = self.config.get("weather", "city_name")

        self.weather_service = WeatherService(lat, lon)

        def fetch():
            data = self.weather_service.fetch_weather()
            if data:
                self.after(0, lambda: self.render_weather(data, city))

        threading.Thread(target=fetch, daemon=True).start()

        # Schedule next update in 30 minutes
        self.after(30 * 60 * 1000, self.update_weather)

    def render_weather(self, data, city_name):
        current = data.get("current_weather", {})
        daily = data.get("daily", {})

        temp = current.get("temperature")
        code = current.get("weathercode")
        desc = WeatherService.get_weather_description(code)

        self.city_label.config(text=city_name)
        self.temp_label.config(text=f"{temp}°C")
        self.desc_label.config(text=desc)

        # Simple Forecast (Today + 2 days)
        for widget in self.forecast_frame.winfo_children():
            widget.destroy()

        if "time" in daily:
            for i in range(min(3, len(daily["time"]))):
                day_date = daily["time"][i]
                day_min = daily["temperature_2m_min"][i]
                day_max = daily["temperature_2m_max"][i]

                f_frame = tk.Frame(self.forecast_frame, bg=Styles.BG_PANEL)
                f_frame.pack(side="left", expand=True, fill="both")

                tk.Label(f_frame, text=day_date[5:], font=Styles.FONT_SMALL, bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack()
                tk.Label(f_frame, text=f"{day_max}° / {day_min}°", font=Styles.FONT_SMALL, bg=Styles.BG_PANEL, fg=Styles.ACCENT_2).pack()
