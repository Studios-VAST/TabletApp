import json
import os
import sys

class ConfigManager:
    DEFAULT_CONFIG = {
        "weather": {
            "latitude": 52.52,
            "longitude": 13.41,
            "city_name": "Berlin"
        },
        "calendar": {
            "ics_url": ""
        },
        "browser": {
            "command": "chromium-browser"
        }
    }

    def __init__(self, config_filename="config.json"):
        # Determine the directory where this script/application is located
        base_path = os.path.dirname(os.path.abspath(__file__))
        self.config_path = os.path.join(base_path, config_filename)
        self.config = self.load_config()

    def load_config(self):
        if not os.path.exists(self.config_path):
            self.save_config(self.DEFAULT_CONFIG)
            return self.DEFAULT_CONFIG.copy()

        try:
            with open(self.config_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return self.DEFAULT_CONFIG.copy()

    def save_config(self, config=None):
        if config is not None:
            self.config = config

        try:
            with open(self.config_path, "w") as f:
                json.dump(self.config, f, indent=4)
        except OSError as e:
            print(f"Error saving config: {e}")

    def get(self, section, key, default=None):
        return self.config.get(section, {}).get(key, default)

    def set(self, section, key, value):
        if section not in self.config:
            self.config[section] = {}
        self.config[section][key] = value
        self.save_config()
