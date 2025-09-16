"""
API routes for AYUSH-ICD11 term mappings
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.schemas import (
    TermMappingRequest, 
    AddMappingRequest, 
    MappingResponse, 
    APIResponse,
    MappingListResponse
)
from app.services.mapping_service import MappingService

router = APIRouter()

@router.post("/map-term", response_model=APIResponse)
async def map_term(
    request: TermMappingRequest,
    db: Session = Depends(get_db)
):
    """
    Map AYUSH term to ICD-11 and TM2 codes
    
    - **term**: AYUSH terminology to map
    
    Returns mapping with ICD-11 code, TM2 code, and description
    """
    service = MappingService(db)
    
    try:
        mapping = service.get_mapping_by_term(request.term)
        
        if not mapping:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No mapping found for term: {request.term}"
            )
        
        return APIResponse(
            status="success",
            data={
                "term": mapping.term,
                "icd11": mapping.icd11_code,
                "tm2": mapping.tm2_code,
                "description": mapping.description,
                "ayush_system": mapping.ayush_system
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/mappings", response_model=MappingListResponse)
async def get_all_mappings(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """
    Get all available AYUSH term mappings
    
    - **limit**: Maximum number of mappings to return (default: 100)
    - **offset**: Number of mappings to skip (default: 0)
    
    Returns list of all available mappings
    """
    service = MappingService(db)
    
    try:
        mappings, total = service.get_all_mappings(limit=limit, offset=offset)
        
        mapping_responses = [
            MappingResponse(
                term=mapping.term,
                icd11=mapping.icd11_code,
                tm2=mapping.tm2_code,
                description=mapping.description,
                ayush_system=mapping.ayush_system,
                created_at=mapping.created_at
            ) for mapping in mappings
        ]
        
        return MappingListResponse(
            status="success",
            data=mapping_responses,
            total=total,
            message=f"Retrieved {len(mapping_responses)} mappings"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.post("/add-mapping", response_model=APIResponse)
async def add_mapping(
    request: AddMappingRequest,
    db: Session = Depends(get_db)
):
    """
    Add a new AYUSH term mapping
    
    - **term**: AYUSH terminology
    - **icd11_code**: ICD-11 classification code
    - **tm2_code**: Traditional Medicine Module 2 code
    - **description**: Description of the mapping
    - **ayush_system**: AYUSH system (Ayurveda, Yoga, Unani, Siddha, Homeopathy)
    
    Creates a new mapping entry
    """
    service = MappingService(db)
    
    try:
        # Check if mapping already exists
        existing_mapping = service.get_mapping_by_term(request.term)
        if existing_mapping:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Mapping for term '{request.term}' already exists"
            )
        
        # Create new mapping
        new_mapping = service.create_mapping(
            term=request.term,
            icd11_code=request.icd11_code,
            tm2_code=request.tm2_code,
            description=request.description,
            ayush_system=request.ayush_system
        )
        
        return APIResponse(
            status="success",
            data={
                "term": new_mapping.term,
                "icd11": new_mapping.icd11_code,
                "tm2": new_mapping.tm2_code,
                "description": new_mapping.description,
                "ayush_system": new_mapping.ayush_system
            },
            message="Mapping created successfully"
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/search", response_model=MappingListResponse)
async def search_mappings(
    query: str,
    ayush_system: str = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """
    Search mappings by term or description
    
    - **query**: Search term
    - **ayush_system**: Filter by AYUSH system (optional)
    - **limit**: Maximum results to return
    
    Returns matching mappings
    """
    service = MappingService(db)
    
    try:
        mappings = service.search_mappings(
            query=query,
            ayush_system=ayush_system,
            limit=limit
        )
        
        mapping_responses = [
            MappingResponse(
                term=mapping.term,
                icd11=mapping.icd11_code,
                tm2=mapping.tm2_code,
                description=mapping.description,
                ayush_system=mapping.ayush_system,
                created_at=mapping.created_at
            ) for mapping in mappings
        ]
        
        return MappingListResponse(
            status="success",
            data=mapping_responses,
            total=len(mapping_responses),
            message=f"Found {len(mapping_responses)} matching mappings"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )