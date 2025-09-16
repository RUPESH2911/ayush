"""
SQLAlchemy database models
"""

from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base


class TermMapping(Base):
    """Database model for AYUSH term mappings"""
    __tablename__ = "term_mappings"
    
    id = Column(Integer, primary_key=True, index=True)
    term = Column(String(255), unique=True, index=True, nullable=False)
    icd11_code = Column(String(50), nullable=False)
    tm2_code = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)
    ayush_system = Column(String(50), default="Ayurveda")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def to_dict(self):
        """Convert model instance to dictionary"""
        return {
            "id": self.id,
            "term": self.term,
            "icd11": self.icd11_code,
            "tm2": self.tm2_code,
            "description": self.description,
            "ayush_system": self.ayush_system,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }