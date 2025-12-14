# FastAPI Authentication API

A backend API built with FastAPI and MongoDB featuring JWT authentication and authorization middleware.

## Features

- **User Registration (Sign Up)** - Create new user accounts
- **User Login** - Authenticate and receive JWT tokens
- **JWT Authorization Middleware** - Protect routes with token-based authentication
- **Role-based Access Control** - Support for regular users and superusers
- **MongoDB Integration** - Async database operations with Motor

## Project Structure

```
myDummyProject/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # MongoDB connection
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py          # User Pydantic models
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication endpoints
│   │   └── users.py         # User management endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   └── user_service.py  # User business logic
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── auth.py          # Authorization middleware
│   └── utils/
│       ├── __init__.py
│       └── security.py      # Password hashing & JWT utilities
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
├── run.py                   # Application runner
└── README.md
```

## Setup

### Prerequisites

- Python 3.9+
- MongoDB running locally or a MongoDB Atlas connection string

### Installation

1. **Create and activate virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Linux/Mac
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   
   Edit the `.env` file with your settings:
   ```
   MONGODB_URL=mongodb://localhost:27017
   DATABASE_NAME=fastapi_auth_db
   SECRET_KEY=your-super-secret-key-change-this-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

4. **Run the application:**
   ```bash
   python run.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Access the API:**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/signup` | Register a new user |
| POST | `/api/auth/login` | Login and get JWT token |

### Users (Protected)

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/api/users/me` | Get current user profile | Authenticated |
| GET | `/api/users/{id}` | Get user by ID | Authenticated |
| GET | `/api/users/` | List all users | Admin only |

## Usage Examples

### Sign Up
```bash
curl -X POST "http://localhost:8000/api/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "password": "securepassword123"
  }'
```

### Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

### Access Protected Route
```bash
curl -X GET "http://localhost:8000/api/users/me" \
  -H "Authorization: Bearer <your_jwt_token>"
```

## Security Notes

- Change the `SECRET_KEY` in production to a secure random string
- Configure CORS origins appropriately for production
- Use HTTPS in production
- Store sensitive credentials securely
