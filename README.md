# Book Library System — Backend

REST API for managing a book library with JWT authentication.

## Tech Stack

- Django
- Django REST Framework
- PostgreSQL
- SimpleJWT
- python-decouple

## Prerequisites

- Python 3.12
- PostgreSQL

## Setup

1. Clone the repo
2. Create virtual environment
3. Install dependencies
4. Configure environment variables
5. Run migrations
6. Start the server

```bash
# Clone the repository
git clone <repository-url>
cd books-library-management-system/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate


# Install dependencies
pip install -r requirements.txt

# Copy .env.example to .env and fill in values
cp .env.example .env

# Run migrations
python manage.py migrate

# Start the server
python manage.py runserver
```

## API Endpoints

| Method | Endpoint              | Description          | Auth Required |
|--------|-----------------------|----------------------|---------------|
| POST   | /api/auth/register/   | Register user        | No            |
| POST   | /api/auth/login/      | Login, get tokens    | No            |
| POST   | /api/auth/refresh/    | Refresh access token | No            |
| GET    | /api/books/           | List all books       | Yes           |
| POST   | /api/books/           | Add new book         | Yes           |
| GET    | /api/books/<id>/      | Book detail          | Yes           |
| PUT    | /api/books/<id>/      | Update book          | Yes           |
| DELETE | /api/books/<id>/      | Delete book          | Yes           |

## Environment Variables

Copy `.env.example` to `.env` and configure the following variables:

- `SECRET_KEY` - Django secret key for cryptographic signing
- `DEBUG` - Enable/disable debug mode (True/False)
- `DB_NAME` - PostgreSQL database name
- `DB_USER` - PostgreSQL username
- `DB_PASSWORD` - PostgreSQL password
- `DB_HOST` - Database host (default: localhost)
- `DB_PORT` - Database port (default: 5432)
