import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}

# SQLite (Development)
DATABASE_URL = "sqlite:///./resume.db"

# MySQL (Production - Uncomment when needed)
# DATABASE_URL = "mysql+pymysql://username:password@localhost/resume_db"
