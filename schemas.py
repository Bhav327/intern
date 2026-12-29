from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional

class RegisterIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    email: EmailStr
    role: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut

class ProfileIn(BaseModel):
    branch: str = ""
    graduation_year: Optional[int] = None
    skills: str = ""
    interests: str = ""

class InternshipIn(BaseModel):
    title: str
    company: str
    location: str = "Remote"
    description: str
    required_skills: str = ""
    stipend: str = "Not specified"
    duration: str = "Not specified"
    apply_url: str = ""

class InternshipOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    company: str
    location: str
    description: str
    required_skills: str
    stipend: str
    duration: str
    apply_url: str
    is_active: bool

class ApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    internship_id: int
    status: str
