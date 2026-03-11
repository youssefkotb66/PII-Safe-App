from .Sanitizer import Sanitizer


class Redact(Sanitizer):

    def __init__(self):
        super().__init__()
        pass



    def redact(self, text):
        return text