from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text, Float, func
from sqlalchemy.orm import relationship
from ..database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), default="student", nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    profile = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")

class StudentProfile(Base):
    __tablename__ = "student_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    branch = Column(String(100), default="")
    graduation_year = Column(Integer, nullable=True)
    skills = Column(Text, default="")
    interests = Column(Text, default="")
    resume_path = Column(String(500), nullable=True)
    user = relationship("User", back_populates="profile")

class Internship(Base):
    __tablename__ = "internships"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(180), nullable=False)
    company = Column(String(180), nullable=False)
    location = Column(String(180), default="Remote")
    description = Column(Text, nullable=False)
    required_skills = Column(Text, default="")
    stipend = Column(String(100), default="Not specified")
    duration = Column(String(100), default="Not specified")
    apply_url = Column(String(1000), default="")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    internship_id = Column(Integer, ForeignKey("internships.id", ondelete="CASCADE"), nullable=False)
    status = Column(String(40), default="saved")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
