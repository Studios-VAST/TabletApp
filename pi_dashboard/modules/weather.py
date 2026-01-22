import requests
import datetime

class WeatherService:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon
        self.base_url = "https://api.open-meteo.com/v1/forecast"

    def fetch_weather(self):
        try:
            params = {
                "latitude": self.lat,
                "longitude": self.lon,
                "current_weather": "true",
                "daily": "temperature_2m_max,temperature_2m_min,weathercode",
                "timezone": "auto"
            }
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Weather API Error: {e}")
            return None

    @staticmethod
    def get_weather_description(code):
        # WMO Weather interpretation codes (WW)
        # https://open-meteo.com/en/docs
        if code == 0: return "Clear sky"
        if code in [1, 2, 3]: return "Partly cloudy"
        if code in [45, 48]: return "Fog"
        if code in [51, 53, 55]: return "Drizzle"
        if code in [61, 63, 65]: return "Rain"
        if code in [71, 73, 75]: return "Snow"
        if code in [80, 81, 82]: return "Rain showers"
        if code in [95, 96, 99]: return "Thunderstorm"
        return "Unknown"
