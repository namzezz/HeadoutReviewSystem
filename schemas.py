from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class ReviewBase(BaseModel):
    user_id: int
    prod_id: int
    rating: int
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass

class ReviewUpdate(BaseModel):
    user_id : int
    rating: Optional[int] = None
    comment: Optional[str] = None

class ReviewOut(ReviewBase):
    rev_id: int
    timestamp: datetime

    class Config:
        orm_mode = True
