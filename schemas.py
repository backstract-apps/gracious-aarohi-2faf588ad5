from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None


class ReadContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostContactSubmissions(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    submitted_at: Optional[Any]=None

    class Config:
        from_attributes = True

