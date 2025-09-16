"""
Business logic for AYUSH-ICD11 term mapping operations
"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Tuple, Optional

from app.models.database import TermMapping


class MappingService:
    """Service class for handling term mapping business logic"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_mapping_by_term(self, term: str) -> Optional[TermMapping]:
        """
        Retrieve mapping by AYUSH term
        
        Args:
            term (str): AYUSH term to search for
            
        Returns:
            TermMapping or None: Mapping object if found, None otherwise
        """
        return self.db.query(TermMapping).filter(
            TermMapping.term == term.lower().strip()
        ).first()
    
    def get_all_mappings(self, limit: int = 100, offset: int = 0) -> Tuple[List[TermMapping], int]:
        """
        Retrieve all mappings with pagination
        
        Args:
            limit (int): Maximum number of results
            offset (int): Number of results to skip
            
        Returns:
            Tuple[List[TermMapping], int]: List of mappings and total count
        """
        query = self.db.query(TermMapping)
        total = query.count()
        mappings = query.offset(offset).limit(limit).all()
        
        return mappings, total
    
    def create_mapping(
        self, 
        term: str, 
        icd11_code: str, 
        tm2_code: str, 
        description: str,
        ayush_system: str = "Ayurveda"
    ) -> TermMapping:
        """
        Create a new term mapping
        
        Args:
            term (str): AYUSH term
            icd11_code (str): ICD-11 classification code
            tm2_code (str): Traditional Medicine Module 2 code
            description (str): Description of the mapping
            ayush_system (str): AYUSH system type
            
        Returns:
            TermMapping: Created mapping object
        """
        mapping = TermMapping(
            term=term.lower().strip(),
            icd11_code=icd11_code,
            tm2_code=tm2_code,
            description=description,
            ayush_system=ayush_system
        )
        
        self.db.add(mapping)
        self.db.commit()
        self.db.refresh(mapping)
        
        return mapping
    
    def search_mappings(
        self, 
        query: str, 
        ayush_system: Optional[str] = None,
        limit: int = 50
    ) -> List[TermMapping]:
        """
        Search mappings by term or description
        
        Args:
            query (str): Search query
            ayush_system (Optional[str]): Filter by AYUSH system
            limit (int): Maximum results to return
            
        Returns:
            List[TermMapping]: List of matching mappings
        """
        db_query = self.db.query(TermMapping).filter(
            or_(
                TermMapping.term.contains(query.lower()),
                TermMapping.description.contains(query.lower())
            )
        )
        
        if ayush_system:
            db_query = db_query.filter(TermMapping.ayush_system == ayush_system)
        
        return db_query.limit(limit).all()
    
    def update_mapping(
        self, 
        term: str, 
        icd11_code: Optional[str] = None,
        tm2_code: Optional[str] = None,
        description: Optional[str] = None,
        ayush_system: Optional[str] = None
    ) -> Optional[TermMapping]:
        """
        Update an existing mapping
        
        Args:
            term (str): AYUSH term to update
            icd11_code (Optional[str]): New ICD-11 code
            tm2_code (Optional[str]): New TM2 code
            description (Optional[str]): New description
            ayush_system (Optional[str]): New AYUSH system
            
        Returns:
            Optional[TermMapping]: Updated mapping or None if not found
        """
        mapping = self.get_mapping_by_term(term)
        
        if not mapping:
            return None
        
        if icd11_code:
            mapping.icd11_code = icd11_code
        if tm2_code:
            mapping.tm2_code = tm2_code
        if description:
            mapping.description = description
        if ayush_system:
            mapping.ayush_system = ayush_system
        
        self.db.commit()
        self.db.refresh(mapping)
        
        return mapping
    
    def delete_mapping(self, term: str) -> bool:
        """
        Delete a mapping by term
        
        Args:
            term (str): AYUSH term to delete
            
        Returns:
            bool: True if deleted, False if not found
        """
        mapping = self.get_mapping_by_term(term)
        
        if not mapping:
            return False
        
        self.db.delete(mapping)
        self.db.commit()
        
        return True