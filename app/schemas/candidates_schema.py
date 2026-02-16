from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class CandidateBase(BaseModel):
    full_name: str
    dob: date
    contact_number: str = Field(..., min_length=10, max_length=15)
    contact_address: str
    education: str
    graduation_year: int
    years_of_experience: float
    skills: str

class CandidateResponse(CandidateBase):
    id: int
    resume_file_path: str

    class Config:
        orm_mode = True
