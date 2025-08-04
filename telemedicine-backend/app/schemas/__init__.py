from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    status: str
    timestamp: datetime

class AppointmentOut(AppointmentCreate):
    id: int
