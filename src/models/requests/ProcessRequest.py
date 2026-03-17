from pydantic import BaseModel


class ProcessRequest(BaseModel):

    text: str
    operation: str
    args: dict