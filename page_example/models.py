import pydantic


class Quote(pydantic.BaseModel):
    content: str
    author: str
