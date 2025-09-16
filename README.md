# AYUSH-ICD11 Integration API

## Project Overview
This is a production-ready backend application developed for Smart India Hackathon (SIH25026) that integrates AYUSH terminologies with ICD-11 via the Traditional Medicine Module (TM2) for EMR systems.

## Features

### Core Functionality
- **Term Mapping**: Map AYUSH terms to ICD-11 and TM2 codes
- **Mapping Management**: Add, retrieve, and search mappings
- **Multi-System Support**: Supports all AYUSH systems (Ayurveda, Yoga, Unani, Siddha, Homeopathy)
- **Data Validation**: Comprehensive input validation using Pydantic
- **Error Handling**: Robust error handling with informative responses

### Technical Features
- **FastAPI Framework**: High-performance, modern Python web framework
- **SQLite Database**: Lightweight, serverless database for storage
- **SQLAlchemy ORM**: Database operations with object-relational mapping
- **OpenAPI/Swagger**: Auto-generated API documentation
- **Clean Architecture**: Modular, maintainable code structure
- **Type Hints**: Full Python type annotation support

## API Endpoints

### 1. Map AYUSH Term
```
POST /api/v1/map-term
```
**Request Body:**
```json
{
  "term": "fever"
}
```
**Response:**
```json
{
  "status": "success",
  "data": {
    "term": "fever",
    "icd11": "1C62.Z",
    "tm2": "TM001",
    "description": "Ayurvedic treatment for fever using Tulsi, Giloy and other herbs"
  }
}
```

### 2. Get All Mappings
```
GET /api/v1/mappings?limit=100&offset=0
```
**Response:**
```json
{
  "status": "success",
  "data": [...],
  "total": 10,
  "message": "Retrieved 10 mappings"
}
```

### 3. Add New Mapping
```
POST /api/v1/add-mapping
```
**Request Body:**
```json
{
  "term": "back pain",
  "icd11_code": "ME84.0",
  "tm2_code": "TM011",
  "description": "Ayurvedic treatment for back pain",
  "ayush_system": "Ayurveda"
}
```

### 4. Search Mappings
```
GET /api/v1/search?query=fever&ayush_system=Ayurveda&limit=50
```

## Project Structure
```
app/
├── __init__.py
├── main.py              # FastAPI application entry point
├── database.py          # Database configuration and connection
├── models/
│   ├── __init__.py
│   ├── schemas.py       # Pydantic models for validation
│   └── database.py      # SQLAlchemy database models
├── routes/
│   ├── __init__.py
│   └── mappings.py      # API route handlers
├── services/
│   ├── __init__.py
│   └── mapping_service.py # Business logic layer
└── utils/
    ├── __init__.py
    └── seed_data.py      # Database seeding utilities
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation
1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python -m app.main
   ```
   Or use uvicorn directly:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Access the API**
   - API Base URL: http://localhost:8000
   - Swagger Documentation: http://localhost:8000/docs
   - ReDoc Documentation: http://localhost:8000/redoc

## Database

The application uses SQLite database (`ayush_mappings.db`) which is automatically created on first run. The database is seeded with 10 dummy AYUSH-ICD11 mappings covering various conditions across different AYUSH systems.

### Sample Data Included
- **Ayurveda**: fever, headache, cough, joint pain, indigestion, diabetes
- **Yoga**: anxiety
- **Unani**: insomnia
- **Siddha**: hypertension
- **Homeopathy**: skin disorders

## Response Format

All API responses follow a consistent format:
```json
{
  "status": "success|error",
  "data": {...},
  "message": "Optional message",
  "errors": ["Optional error list"]
}
```

## Error Handling

The API provides comprehensive error handling:
- **400 Bad Request**: Invalid input data
- **404 Not Found**: Term mapping not found
- **409 Conflict**: Mapping already exists
- **500 Internal Server Error**: Server-side errors

## Future Extensions

This API is designed for easy extension and integration with:
- **HAPI FHIR Server**: For HL7 FHIR standard compliance
- **EMR Systems**: Integration with existing Electronic Medical Records
- **Authentication**: JWT-based user authentication
- **Advanced Search**: Full-text search and filtering
- **Audit Logging**: Track API usage and changes
- **Caching**: Redis-based caching for improved performance

## Development

### Adding New Mappings
Use the `/add-mapping` endpoint or extend the seed data in `app/utils/seed_data.py`.

### Database Migrations
For schema changes, modify `app/models/database.py` and restart the application. The database will be recreated automatically.

### Testing
The API can be tested using:
- Swagger UI at `/docs`
- cURL commands
- Postman or similar API testing tools
- Python requests library

## Production Deployment

For production deployment:
1. Use PostgreSQL or MySQL instead of SQLite
2. Set environment variables for database connection
3. Use a production WSGI server like Gunicorn
4. Implement proper logging and monitoring
5. Add authentication and authorization
6. Use Docker for containerization

## License
This project is developed for Smart India Hackathon 2025 (SIH25026).