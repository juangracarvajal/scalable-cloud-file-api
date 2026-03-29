from typing import Optional

from pydantic import BaseModel


class UserBO(BaseModel):
    username: str
    email: str
    address: Optional[str] = None
    hashed_password: str
