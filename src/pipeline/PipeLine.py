from controllers import SanitizationController, DetectionController
from .RiskCalculator import RiskCalculator


class PipeLine:


    def __init__(self, dector_controller: DetectionController, 
                 sanitization_controller: SanitizationController,
                 risk_calculator: RiskCalculator):
        self.dector_controller = dector_controller
        self.sanitization_controller = sanitization_controller
        self.risk_calculator = risk_calculator


    def get_entities(self, text: str) -> list:
        results = self.dector_controller.detect_ner(text)
        entities = {}
        response = []
        for result in results:
            for entity in result:
                if entity["text"] in entities:
                    continue
                else:
                    entities[entity["text"]] =  entity["label"]
                    response.append(entity)
        return response
    

    def process(self, text: str, operation: str, user_args = None) -> dict:

        entities = self.get_entities(text)
        sanitized_text = self.sanitization_controller.sanitize(text, 
                                                               entities, 
                                                               operation,
                                                               user_args)

        risk_score = self.risk_calculator.compute(entities)

        return {
            "sanitized_text": sanitized_text,
            "entities": entities,
            "risk_score": risk_score
        }