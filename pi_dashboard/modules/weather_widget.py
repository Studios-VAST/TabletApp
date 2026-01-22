import tkinter as tk
from ui.styles import Styles
from modules.weather import WeatherService
import threading
import datetime

class WeatherWidget(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_PANEL)
        self.config = config_manager
        self.weather_service = None
        self.weather_data = None
        self.current_view = "daily" # or "weekly"

        # --- Top Section: Current Weather ---
        self.top_section = tk.Frame(self, bg=Styles.BG_PANEL)
        self.top_section.pack(side="top", fill="x", pady=20)

        # City Name
        self.city_label = tk.Label(self.top_section, text="Loading...", font=("Helvetica", 32, "bold"), bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
        self.city_label.pack()

        # Big Temp
        self.temp_label = tk.Label(self.top_section, text="--°", font=("Helvetica", 96, "bold"), bg=Styles.BG_PANEL, fg=Styles.ACCENT_2)
        self.temp_label.pack()

        # Description
        self.desc_label = tk.Label(self.top_section, text="", font=("Helvetica", 20), bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
        self.desc_label.pack(pady=5)

        # --- Middle Section: View Toggle ---
        self.toggle_frame = tk.Frame(self, bg=Styles.BG_PANEL)
        self.toggle_frame.pack(pady=10)

        self.btn_daily = tk.Button(self.toggle_frame, text="Today", command=lambda: self.set_view("daily"),
                                   bg=Styles.ACCENT_1, fg=Styles.BG_DARK, font=Styles.FONT_MEDIUM, width=10)
        self.btn_daily.pack(side="left", padx=5)

        self.btn_weekly = tk.Button(self.toggle_frame, text="Week", command=lambda: self.set_view("weekly"),
                                    bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT, font=Styles.FONT_MEDIUM, width=10)
        self.btn_weekly.pack(side="left", padx=5)

        # --- Bottom Section: Forecast ---
        self.forecast_container = tk.Frame(self, bg=Styles.BG_PANEL)
        self.forecast_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Start update loop
        self.after(1000, self.update_weather)

    def set_view(self, view):
        self.current_view = view
        # Update button styles
        if view == "daily":
            self.btn_daily.configure(bg=Styles.ACCENT_1, fg=Styles.BG_DARK)
            self.btn_weekly.configure(bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
        else:
            self.btn_daily.configure(bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT)
            self.btn_weekly.configure(bg=Styles.ACCENT_1, fg=Styles.BG_DARK)

        if self.weather_data:
            self.render_forecast()

    def update_weather(self):
        lat = self.config.get("weather", "latitude")
        lon = self.config.get("weather", "longitude")
        city = self.config.get("weather", "city_name")

        self.weather_service = WeatherService(lat, lon)

        def fetch():
            data = self.weather_service.fetch_weather()
            if data:
                self.after(0, lambda: self.render_weather(data, city))

        threading.Thread(target=fetch, daemon=True).start()
        self.after(30 * 60 * 1000, self.update_weather)

    def render_weather(self, data, city_name):
        self.weather_data = data
        current = data.get("current_weather", {})

        temp = current.get("temperature")
        code = current.get("weathercode")
        desc = WeatherService.get_weather_description(code)

        self.city_label.config(text=city_name)
        self.temp_label.config(text=f"{temp}°")
        self.desc_label.config(text=desc)

        self.render_forecast()

    def render_forecast(self):
        # Clear existing
        for widget in self.forecast_container.winfo_children():
            widget.destroy()

        daily = self.weather_data.get("daily", {})
        if not daily or "time" not in daily:
            return

        if self.current_view == "daily":
            # Show details for Today: Sunrise, Sunset, Wind, etc. if available?
            # Open-Meteo basic daily gives Min/Max. Current gives wind.
            # Let's show a big card for Today + Tomorrow
            self._render_day_card(daily, 0, "Today")
            self._render_day_card(daily, 1, "Tomorrow")

        else:
            # Show list for 7 days
            for i in range(min(7, len(daily["time"]))):
                day_date = daily["time"][i] # YYYY-MM-DD
                # Convert date to Day Name (e.g. Mon)
                dt = datetime.datetime.strptime(day_date, "%Y-%m-%d")
                day_name = dt.strftime("%a")

                day_min = daily["temperature_2m_min"][i]
                day_max = daily["temperature_2m_max"][i]

                row = tk.Frame(self.forecast_container, bg=Styles.BG_PANEL)
                row.pack(fill="x", pady=5)

                tk.Label(row, text=day_name, font=("Helvetica", 18), width=5, anchor="w", bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack(side="left")
                tk.Label(row, text=f"{day_max}° / {day_min}°", font=("Helvetica", 18), bg=Styles.BG_PANEL, fg=Styles.ACCENT_2).pack(side="right")

    def _render_day_card(self, daily, index, title):
        if index >= len(daily["time"]): return

        day_min = daily["temperature_2m_min"][index]
        day_max = daily["temperature_2m_max"][index]

        card = tk.Frame(self.forecast_container, bg="#2a2a2a", padx=15, pady=15)
        card.pack(fill="x", pady=10)

        tk.Label(card, text=title, font=("Helvetica", 20, "bold"), bg="#2a2a2a", fg=Styles.FG_LIGHT).pack(anchor="w")
        tk.Label(card, text=f"High: {day_max}°  Low: {day_min}°", font=("Helvetica", 18), bg="#2a2a2a", fg=Styles.ACCENT_2).pack(anchor="w")
