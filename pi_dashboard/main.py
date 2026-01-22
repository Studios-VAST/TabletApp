import tkinter as tk
from ui.window import MainWindow
from ui.home_frame import HomeFrame
from config_manager import ConfigManager

if __name__ == "__main__":
    # Initialize Config
    config = ConfigManager()

    # Create Main Window
    app = MainWindow()

    # Add Scenes
    app.add_frame("home", HomeFrame, config_manager=config)

    from ui.recipe_frame import RecipeFrame
    app.add_frame("recipes", RecipeFrame, config_manager=config)

    from ui.settings_frame import SettingsFrame
    app.add_frame("settings", SettingsFrame, config_manager=config)

    # Start App
    app.start()
