from .Sanitizer import Sanitizer
from config import get_settings
import hmac 
import hashlib


class Pseudonymizer(Sanitizer):

    def __init__(self, cache: dict = None):
        super().__init__()
        self.secret_key = get_settings().SECRET_KEY.encode()
        self.cache = cache if cache is not None else {}
        self.counters = {}

    def create_hash(self, value: str):
        return hmac.new(
            self.secret_key,
            value.encode(),
            hashlib.sha256
        ).hexdigest()
    

    def pseudonymize(self, text: str, value: str, label: str) -> str:

        hashed = f"{label}:{self.create_hash(value)}"

        if hashed in self.cache:
            token = self.cache[hashed]
        else:
            count = self.counters.get(label, 0) + 1
            self.counters[label] = count

            token = f"{label.upper()}_{count:03d}"

            self.cache[hashed] = token

        return text.replace(value, token)