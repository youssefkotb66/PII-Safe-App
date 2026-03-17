from .Detection import Detection
import spacy

class SpacyDetection(Detection):
    def __init__(self):
        super().__init__()
        self.nlp = spacy.load("en_core_web_sm")


    def detect(self, text):

        doc = self.nlp(text)

        entities = []

        for ent in doc.ents:
            entities.append({
                "text": ent.text,
                "label": ent.label_.lower(),
                "start": ent.start_char,
                "end": ent.end_char
            })

        return entities