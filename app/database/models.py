from sqlalchemy import Column, Integer, String, Text, Float, Date, DateTime
from sqlalchemy.sql import func
from app.database.db import Base

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    dob = Column(Date, nullable=False)
    contact_number = Column(String(15), nullable=False)
    contact_address = Column(Text, nullable=False)
    education = Column(String(100), nullable=False)
    graduation_year = Column(Integer, nullable=False)
    years_of_experience = Column(Float, nullable=False)
    skills = Column(Text, nullable=False)
    resume_file_path = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
