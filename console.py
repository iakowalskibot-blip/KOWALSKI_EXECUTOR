class Console:
    def __init__(self):
        self.messages = []

    def log(self, message):
        self.messages.append(str(message))

    def clear(self):
        self.messages.clear()

    def get_messages(self):
        return "\n".join(self.messages)
