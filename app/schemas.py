from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = ""
    category: Optional[str] = "other"
    location: Optional[str] = ""
    status: Optional[str] = "found"
    contact: Optional[str] = ""

class ItemCreate(ItemBase):
    pass

class ItemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    contact: Optional[str] = None
    is_returned: Optional[bool] = None

class ItemOut(ItemBase):
    id: int
    created_at: datetime
    is_returned: bool

    class Config:
        from_attributes = True
