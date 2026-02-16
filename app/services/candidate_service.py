from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.database.models import Candidate
from app.utils.file_handler import save_resume_file, delete_resume_file

def create_candidate(db: Session, data, file):
    file_path = save_resume_file(file)

    candidate = Candidate(
        full_name=data.full_name,
        dob=data.dob,
        contact_number=data.contact_number,
        contact_address=data.contact_address,
        education=data.education,
        graduation_year=data.graduation_year,
        years_of_experience=data.years_of_experience,
        skills=data.skills,
        resume_file_path=file_path,
    )

    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    return candidate


def get_candidates(db: Session, skill=None, experience=None, graduation_year=None):
    query = db.query(Candidate)

    if skill:
        query = query.filter(Candidate.skills.ilike(f"%{skill}%"))

    if experience:
        query = query.filter(Candidate.years_of_experience >= float(experience))

    if graduation_year:
        query = query.filter(Candidate.graduation_year == int(graduation_year))

    return query.all()


def get_candidate_by_id(db: Session, candidate_id: int):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate


def delete_candidate(db: Session, candidate_id: int):
    candidate = get_candidate_by_id(db, candidate_id)

    delete_resume_file(candidate.resume_file_path)

    db.delete(candidate)
    db.commit()

    return {"message": "Candidate deleted successfully"}
