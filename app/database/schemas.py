from pydantic import BaseModel,EmailStr
from datetime import datetime


class EventCreate(BaseModel):
    name: str
    location: str
    start_time: datetime
    end_time: datetime
    max_capacity: int

class AttendeeCreate(BaseModel):
    name: str
    email: str


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str