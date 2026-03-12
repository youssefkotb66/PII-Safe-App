from .BaseController import BaseController
from core.sanitization import Pseudonymizer, Redact
from core.policy import PolicyEngine


class SanitizationController(BaseController):

    def __init__(self, policy_file):
        super().__init__()
        self.policy_engine = PolicyEngine(policy_file)
        self.pseudonymizer = Pseudonymizer()
        self.redact = Redact()

    def sanitize(self, text: str, entities: list, operation: str, user_args: dict = None):
        for entity in entities:
            action = self.policy_engine.decide(operation, entity["label"].lower())


            if action == "redact":
                text = self.redact.redact(text, entity["text"], entity["label"])

            elif action == "pseudonymize":
                text = self.pseudonymizer.pseudonymize(
                    text,
                    entity["text"],
                    entity["label"]
                )

        return text