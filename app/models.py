from pydantic import BaseModel


class Ticketing(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
