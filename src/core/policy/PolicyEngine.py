import yaml

class PolicyEngine:

    def __init__(self, policy_file):
        with open(policy_file) as f:
            self.policy = yaml.safe_load(f)

    def decide(self, operation, entity_type):

        operations = self.policy.get("operations", {})

        return operations.get(operation, {}).get(entity_type, "allow")