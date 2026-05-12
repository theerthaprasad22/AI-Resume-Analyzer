from database.db import Base, engine
from models.models import User
from database.db import SessionLocal
from utils.security import hash_password

Base.metadata.create_all(bind=engine)
db = SessionLocal()
if not db.query(User).filter(User.email == "admin@resumeai.com").first():
    db.add(User(name="Admin", email="admin@resumeai.com", password_hash=hash_password("admin123"), role="admin"))
if not db.query(User).filter(User.email == "student@example.com").first():
    db.add(User(name="Student User", email="student@example.com", password_hash=hash_password("student123"), role="user"))
db.commit(); db.close()
print("Database initialized. Admin: admin@resumeai.com/admin123 User: student@example.com/student123")
