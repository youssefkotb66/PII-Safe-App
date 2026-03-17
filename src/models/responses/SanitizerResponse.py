from pydantic import BaseModel


class SanitizerResponse(BaseModel):

    sanitized_text: str
    entities: list
    risk_score: list
    