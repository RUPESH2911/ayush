"""
Pydantic models for request/response validation
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime


class TermMappingRequest(BaseModel):
    """Request model for term mapping"""
    term: str = Field(..., min_length=1, max_length=255, description="AYUSH term to map")
    
    @validator('term')
    def validate_term(cls, v):
        if not v.strip():
            raise ValueError('Term cannot be empty or whitespace only')
        return v.strip().lower()


class AddMappingRequest(BaseModel):
    """Request model for adding new mapping"""
    term: str = Field(..., min_length=1, max_length=255, description="AYUSH term")
    icd11_code: str = Field(..., min_length=1, max_length=50, description="ICD-11 code")
    tm2_code: str = Field(..., min_length=1, max_length=50, description="TM2 code")
    description: str = Field(..., min_length=1, max_length=1000, description="Description of the mapping")
    ayush_system: Optional[str] = Field("Ayurveda", max_length=50, description="AYUSH system (Ayurveda, Yoga, Unani, Siddha, Homeopathy)")
    
    @validator('term')
    def validate_term(cls, v):
        return v.strip().lower()
    
    @validator('ayush_system')
    def validate_ayush_system(cls, v):
        if v:
            valid_systems = ["Ayurveda", "Yoga", "Unani", "Siddha", "Homeopathy"]
            if v not in valid_systems:
                raise ValueError(f'AYUSH system must be one of: {", ".join(valid_systems)}')
        return v


class MappingResponse(BaseModel):
    """Response model for mapping data"""
    term: str
    icd11: str
    tm2: str
    description: str
    ayush_system: Optional[str] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class APIResponse(BaseModel):
    """Standard API response format"""
    status: str = Field(..., description="Response status (success/error)")
    data: Optional[dict] = Field(None, description="Response data")
    message: Optional[str] = Field(None, description="Response message")
    errors: Optional[List[str]] = Field(None, description="Error messages")


class MappingListResponse(BaseModel):
    """Response model for listing mappings"""
    status: str
    data: List[MappingResponse]
    total: int
    message: Optional[str] = None