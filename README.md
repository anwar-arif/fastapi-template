# FastAPI Template

A production-ready FastAPI backend template with PostgreSQL integration and comprehensive unit tests.

## Features

- FastAPI framework with async support
- PostgreSQL database integration using SQLAlchemy ORM
- Pydantic models for request/response validation
- CRUD operations for User management
- Environment-based configuration
- Comprehensive unit tests with pytest
- CORS middleware configuration
- Health check endpoint
- Auto-generated API documentation (Swagger/ReDoc)

## Project Structure

```
fastapi-template/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection and session
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   └── user.py
│   ├── routers/             # API routes
│   │   ├── __init__.py
│   │   └── users.py
│   └── crud/                # CRUD operations
│       ├── __init__.py
│       └── user.py
├── tests/                   # Unit tests
│   ├── __init__.py
│   ├── conftest.py
│   └── test_users.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

### Prerequisites

- Python 3.11+
- PostgreSQL 12+

### Installation

1. Clone or navigate to the project directory:
```bash
cd fastapi-template
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` file with your database credentials:
```
DATABASE_URL=postgresql://user:password@localhost:5432/fastapi_db
ENVIRONMENT=development
DEBUG=True
API_V1_PREFIX=/api/v1
PROJECT_NAME=FastAPI Template
```

5. Create the database:
```bash
createdb fastapi_db
```

## Running the Application

Start the development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Root Endpoints
- `GET /` - Welcome message
- `GET /health` - Health check

### User Endpoints (API V1)
- `POST /api/v1/users/` - Create a new user
- `GET /api/v1/users/` - Get list of users (with pagination)
- `GET /api/v1/users/{user_id}` - Get a specific user
- `PUT /api/v1/users/{user_id}` - Update a user
- `DELETE /api/v1/users/{user_id}` - Delete a user

### Example Request

Create a user:
```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "full_name": "John Doe",
    "is_active": true
  }'
```

## Running Tests

Run all tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=app --cov-report=html
```

Run specific test file:
```bash
pytest tests/test_users.py
```

Run tests with verbose output:
```bash
pytest -v
```

## Database Migrations (Optional)

For production, consider using Alembic for database migrations:

```bash
# Initialize Alembic
alembic init alembic

# Create a migration
alembic revision --autogenerate -m "Create users table"

# Apply migrations
alembic upgrade head
```

## Development

### Adding New Models

1. Create model in `app/models/`
2. Create corresponding schema in `app/schemas/`
3. Create CRUD operations in `app/crud/`
4. Create router in `app/routers/`
5. Include router in `app/main.py`
6. Write tests in `tests/`

### Code Style

This project follows PEP 8 style guidelines. Consider using tools like:
- `black` for code formatting
- `flake8` for linting
- `mypy` for type checking

## Deployment

For production deployment:

1. Set `DEBUG=False` in environment variables
2. Use a production ASGI server like Gunicorn with Uvicorn workers:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

3. Set up proper database connection pooling
4. Configure CORS for specific origins
5. Set up logging and monitoring
6. Use environment-specific configuration

## License

MIT License
