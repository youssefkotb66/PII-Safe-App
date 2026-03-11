from .Sanitizer import Sanitizer


class Redact(Sanitizer):

    def __init__(self):
        super().__init__()



    def redact(self, text: str, value: str, label: str) -> str:
       
        return text.replace(value, label.upper())