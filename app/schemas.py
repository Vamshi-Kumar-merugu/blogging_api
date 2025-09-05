from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ArticalBase(BaseModel):
    title: str
    content: str
    tags: Optional[str] = None

class ArticalCreate(ArticalBase):
    pass


class ArticalUpdate(ArticalBase):
    title: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[str] = None

class ArticalResponse(ArticalBase):
    id: int
    title: str
    content: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True