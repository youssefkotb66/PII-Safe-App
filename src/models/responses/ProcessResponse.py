from pydantic import BaseModel


class ProcessResponse(BaseModel):

    sanitized_text: str
    entities: list
    risk_score: list
    