from config import get_settings
from controllers import SanitizationController, DetectionController
from pipeline import PipeLine, RiskCalculator


def get_pipeline():

    settings = get_settings()

    sanitization_controller = SanitizationController(settings.POLICY_FILE)
    detection_controller = DetectionController()
    risk_calculator = RiskCalculator()

    return PipeLine(
        detection_controller,
        sanitization_controller,
        risk_calculator
    )


def get_detection_controller():
    return DetectionController()