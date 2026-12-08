from lupa import LuaRuntime

class LuaEngine:
    def __init__(self):
        self.lua = LuaRuntime(unpack_returned_tuples=True)

    def execute(self, code):
        try:
            result = self.lua.execute(code)
            return str(result) if result is not None else "Script executado!"
        except Exception as error:
            return f"Erro: {error}"
