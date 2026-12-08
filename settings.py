import json
import os

class Settings:
    def __init__(self):
        self.path = "settings.json"
        self.data = {
            "theme": "dark",
            "font_size": 16
        }
        self.load()

    def load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as file:
                    self.data.update(json.load(file))
            except (json.JSONDecodeError, OSError):
                pass

    def save(self):
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=4)
