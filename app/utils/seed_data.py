"""
Utility to seed database with dummy AYUSH-ICD11 mapping data
"""

from sqlalchemy.orm import Session
from app.models.database import TermMapping
from app.services.mapping_service import MappingService


def seed_database(db: Session):
    """
    Seed database with dummy AYUSH terminology mappings
    
    Args:
        db (Session): Database session
    """
    service = MappingService(db)
    
    # Check if data already exists
    existing_count = db.query(TermMapping).count()
    if existing_count > 0:
        print(f"Database already contains {existing_count} mappings. Skipping seed.")
        return
    
    # Dummy AYUSH-ICD11-TM2 mappings
    dummy_mappings = [
        {
            "term": "fever",
            "icd11_code": "1C62.Z",
            "tm2_code": "TM001",
            "description": "Ayurvedic treatment for fever using Tulsi, Giloy and other herbs. Helps reduce body temperature and boost immunity.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "headache",
            "icd11_code": "8A80.1",
            "tm2_code": "TM002",
            "description": "Traditional Ayurvedic approach for headache relief using Brahmi, Shankhpushpi and meditation techniques.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "cough",
            "icd11_code": "MD12.1",
            "tm2_code": "TM003",
            "description": "Ayurvedic remedies for cough including Vasaka, Mulethi, and honey-based preparations.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "joint pain",
            "icd11_code": "FB56.0",
            "tm2_code": "TM004",
            "description": "Traditional treatment for joint pain using Guggulu, Ashwagandha, and therapeutic oil massages.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "indigestion",
            "icd11_code": "DD90.0",
            "tm2_code": "TM005",
            "description": "Ayurvedic digestive support with Triphala, Hingwashtak churna and dietary modifications.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "anxiety",
            "icd11_code": "6B00.0",
            "tm2_code": "TM006",
            "description": "Yoga-based anxiety management through Pranayama, Asanas, and meditation practices.",
            "ayush_system": "Yoga"
        },
        {
            "term": "insomnia",
            "icd11_code": "7A00.0",
            "tm2_code": "TM007",
            "description": "Traditional Unani treatment for sleep disorders using Ustukhuddus, Gul-e-Surkh and lifestyle modifications.",
            "ayush_system": "Unani"
        },
        {
            "term": "diabetes",
            "icd11_code": "5A10.0",
            "tm2_code": "TM008",
            "description": "Ayurvedic management of diabetes mellitus using Gurmar, Karela, Jamun and dietary control.",
            "ayush_system": "Ayurveda"
        },
        {
            "term": "hypertension",
            "icd11_code": "BA00.0",
            "tm2_code": "TM009",
            "description": "Traditional Siddha approach for blood pressure management with Arjuna, Punarnava and stress reduction.",
            "ayush_system": "Siddha"
        },
        {
            "term": "skin disorders",
            "icd11_code": "EA00.Z",
            "tm2_code": "TM010",
            "description": "Homeopathic treatment for various skin conditions with constitutional remedies and lifestyle modifications.",
            "ayush_system": "Homeopathy"
        }
    ]
    
    # Create mappings
    created_count = 0
    for mapping_data in dummy_mappings:
        try:
            service.create_mapping(**mapping_data)
            created_count += 1
            print(f"Created mapping for: {mapping_data['term']}")
        except Exception as e:
            print(f"Error creating mapping for {mapping_data['term']}: {str(e)}")
    
    print(f"Successfully seeded database with {created_count} AYUSH-ICD11 mappings.")