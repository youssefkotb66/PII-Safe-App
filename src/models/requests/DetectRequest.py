from pydantic import BaseModel


class DetectRequest(BaseModel):

    text: str
    args: list[str]