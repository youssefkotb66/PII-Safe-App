from .Sanitizer import Sanitizer
import hmac 
import hashlib


class Pseudonymizer(Sanitizer):

    def __init__(self, secret_key: str, cache: dict = None):
        super().__init__()
        self.secret_key = secret_key.encode()
        self.cache = cache if cache is not None else {}



    def pseudonymize(self, text: str, value: str, label: str) -> str:

        if value in self.cache:
            return self.cache[value]
        

        digest = hmac.new(self.secret_key, value.encode(), hashlib.sha256).hexdigest()[:8]
        token = f"{label.upper()}_{digest}"

        self.cache[value] = token

        return text.replace(value, self.mapping[value])
