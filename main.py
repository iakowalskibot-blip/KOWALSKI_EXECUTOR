from kivy.app import App
from lua_engine import LuaEngine
from interface import ExecutorInterface
from console import Console

class KowalskiExecutor(App):
    def build(self):
        self.engine = LuaEngine()
        self.console = Console()

        self.interface = ExecutorInterface(
            execute_callback=self.execute_script
        )

        return self.interface

    def execute_script(self, code):
        result = self.engine.execute(code)

        self.console.log(result)
        self.interface.show_result(
            self.console.get_messages()
        )

class MainApp(KowalskiExecutor):
    pass

if __name__ == "__main__":
    MainApp().run()
