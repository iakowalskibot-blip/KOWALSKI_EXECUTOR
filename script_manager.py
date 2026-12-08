import os

class ScriptManager:
    def __init__(self, folder="scripts"):
        self.folder = folder
        os.makedirs(self.folder, exist_ok=True)

    def save_script(self, name, code):
        if not name.endswith(".lua"):
            name += ".lua"

        path = os.path.join(self.folder, name)

        with open(path, "w", encoding="utf-8") as file:
            file.write(code)

        return path

    def load_script(self, name):
        path = os.path.join(self.folder, name)

        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    def list_scripts(self):
        return [
            file for file in os.listdir(self.folder)
            if file.endswith(".lua")
        ]
