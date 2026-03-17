from .BaseController import BaseController
from core.detection import RegexDetection, SpacyDetection

class DetectionController(BaseController):
    def __init__(self):
        super().__init__()

        self.detectors = [RegexDetection(), SpacyDetection()]


    def detect_ner(self, text: str):

        entities = []

        for detector in self.detectors:
            entities.append(detector.detect(text))

        return entities