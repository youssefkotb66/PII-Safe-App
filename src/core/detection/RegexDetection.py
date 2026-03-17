from .Detection import Detection
import re

class RegexDetection(Detection):
    def __init__(self):
        super().__init__()
        self.patterns = {
            "EMAIL": re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"),
            "IP": re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"),
        }

    def detect(self, text):

        entities = []

        for label, pattern in self.patterns.items():
            for match in pattern.finditer(text):

                entities.append({
                    "text": match.group(),
                    "label": label.lower(),
                    "start": match.start(),
                    "end": match.end()
                })

        return entities