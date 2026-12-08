from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class ExecutorInterface(BoxLayout):
    def __init__(self, execute_callback, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=12,
            spacing=10,
            **kwargs
        )

        self.editor = TextInput(
            hint_text="Digite seu script Lua...",
            multiline=True,
            font_size=16
        )

        self.console = Label(
            text="Console pronto.",
            size_hint_y=0.25
        )

        run_button = Button(
            text="EXECUTAR SCRIPT",
            size_hint_y=0.15
        )
        run_button.bind(
            on_press=lambda instance: execute_callback(
                self.editor.text
            )
        )

        self.add_widget(Label(
            text="KOWALSKI EXECUTOR",
            size_hint_y=0.12
        ))
        self.add_widget(self.editor)
        self.add_widget(run_button)
        self.add_widget(self.console)

    def show_result(self, result):
        self.console.text = str(result)
