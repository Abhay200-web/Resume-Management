from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.schemas.candidates_schema import CandidateResponse
from app.services import candidate_service
from datetime import date

router = APIRouter(prefix="/candidates", tags=["Candidates"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CandidateResponse)
def create_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skills: str = Form(...),
    resume: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    class Data:
        pass

    data = Data()
    data.full_name = full_name
    data.dob = dob
    data.contact_number = contact_number
    data.contact_address = contact_address
    data.education = education
    data.graduation_year = graduation_year
    data.years_of_experience = years_of_experience
    data.skills = skills

    return candidate_service.create_candidate(db, data, resume)


@router.get("/", response_model=list[CandidateResponse])
def list_candidates(
    skill: str = None,
    experience: float = None,
    graduation_year: int = None,
    db: Session = Depends(get_db)
):
    return candidate_service.get_candidates(db, skill, experience, graduation_year)


@router.get("/{candidate_id}", response_model=CandidateResponse)
def get_candidate(candidate_id: int, db: Session = Depends(get_db)):
    return candidate_service.get_candidate_by_id(db, candidate_id)


@router.delete("/{candidate_id}")
def delete_candidate(candidate_id: int, db: Session = Depends(get_db)):
    return candidate_service.delete_candidate(db, candidate_id)
