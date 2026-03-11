from .Sanitizer import Sanitizer

class Pseudonymizer(Sanitizer):

    def __init__(self):
        super().__init__()
        pass



    def pseudonymize(self, text):
        return text