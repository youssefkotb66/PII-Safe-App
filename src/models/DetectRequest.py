from pydantic import BaseModel


class DetectRequest(BaseModel):

    input: str
    args: list[str]