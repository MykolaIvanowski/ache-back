from pydantic import BaseModel, HttpUrl

class Job(BaseModel):
    id: str
    url: HttpUrl