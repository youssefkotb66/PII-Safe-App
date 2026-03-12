from pydantic import BaseModel


class SanitizerRequest(BaseModel):

    text: str
    operation: str
    args: dict