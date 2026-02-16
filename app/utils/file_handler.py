import os
from fastapi import UploadFile, HTTPException
from app.config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS

def save_resume_file(file: UploadFile) -> str:
    extension = file.filename.split(".")[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Invalid file type")

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())

    return file_path


def delete_resume_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)
