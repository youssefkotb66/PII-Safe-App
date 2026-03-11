from pydantic import BaseModel


class SanitizerRequest(BaseModel):

    text: str
    operation: str
    entities: list
    args: list[str]