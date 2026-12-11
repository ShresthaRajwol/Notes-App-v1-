# Secure Notes API

A RESTful Notes Management API built with **Python, FastAPI, Pydantic v2, and JWT authentication**.

This project demonstrates backend development fundamentals and practical Application Security concepts, including authentication, authorization, input validation, secure API design, and user-specific resource access.

It is being developed as a hands-on learning project toward becoming an Application Security Engineer.

## Project Overview

The Secure Notes API allows authenticated users to create, retrieve, update, list, and delete their personal notes.

Each note belongs to a specific authenticated user. Users cannot access, modify, or delete notes owned by other users.

The application uses a layered backend architecture:

**Router → Authentication → Service → Repository → JSON Storage**

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend programming |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pydantic v2 | Request and response validation |
| PyJWT | JWT creation and verification |
| JSON | Initial data persistence |
| Git & GitHub | Version control |
| Swagger UI | API documentation and manual testing |

## Project Structure

```text
notes_app/
│
├── app/
│   ├── repositories/
│   │   └── notes_repository.py
│   │
│   ├── routers/
│   │   └── notes.py
│   │
│   ├── services/
│   │   └── notes_service.py
│   │
│   ├── auth.py
│   ├── config.py
│   ├── schemas.py
│   └── main.py
│
├── data/
│   └── notes.json
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
└── requirements.txt
```

## Features Implemented

### 1. Notes Management (CRUD)

- Create a note.
- Retrieve all notes belonging to the authenticated user.
- Retrieve an individual note by ID.
- Update an existing note.
- Delete an existing note.

### 2. JWT Authentication

- Generate JWT access tokens.
- Verify JWT signatures using HS256.
- Validate token expiration.
- Protect endpoints using FastAPI HTTPBearer authentication.
- Reject missing, invalid, and expired tokens.

### 3. Ownership-Based Authorization

- Assign note ownership using the authenticated user's identity.
- Prevent users from accessing another user's notes.
- Prevent unauthorized updates and deletions.
- Return a consistent `404 Not Found` response for nonexistent and unauthorized resources.

### 4. Input Validation

- Use Pydantic v2 models for request validation.
- Enforce title and content length restrictions.
- Reject unexpected JSON properties using `ConfigDict(extra="forbid")`.
- Prevent clients from assigning their own note ownership through the create/update request schemas.

### 5. Layered Architecture

- **Router:** Handles HTTP requests, responses and dependencies.
- **Authentication:** Verifies user credentials and JWT tokens.
- **Service:** Implements business logic and ownership checks.
- **Repository:** Handles JSON file persistence.

## API Endpoints

All notes endpoints require a valid JWT access token.

| Method | Endpoint | Description | Success status |
|---|---|---|---|
| GET | `/` | Welcome message | 200 |
| GET | `/health` | Health check | 200 |
| POST | `/notes/` | Create a note | 201 |
| GET | `/notes/` | List authenticated user's notes | 200 |
| GET | `/notes/{note_id}` | Retrieve a note | 200 |
| PUT | `/notes/{note_id}` | Update a note | 200 |
| DELETE | `/notes/{note_id}` | Delete a note | 204 |

### Authentication Header

Protected endpoints expect:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Security Considerations

This project applies several important Application Security principles:

| Security concept | Implementation |
|---|---|
| Authentication | JWT verification |
| Authorization | Server-side ownership checks |
| BOLA / IDOR prevention | Users can only access their own notes |
| Mass assignment prevention | Reject unexpected request fields |
| Input validation | Pydantic schemas and field constraints |
| Token security | Signature and expiration verification |
| Information disclosure prevention | Consistent 404 responses for inaccessible notes |

All user-provided input is treated as untrusted. Authorization decisions are made on the backend rather than relying on frontend restrictions.

## Installation and Setup

### 1. Clone the repository

```cmd
git clone YOUR_GITHUB_REPOSITORY_URL
cd notes_app
```

Replace the repository URL with your actual GitHub repository URL.

### 2. Create a virtual environment

```cmd
python -m venv env
```

### 3. Activate the environment

```cmd
env\Scripts\activate.bat
```

### 4. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file based on `.env.example`.

Example:

```env
APP_ENV=development
SECRET_KEY=replace_with_a_secure_random_secret
```

Use a strong, randomly generated secret key. Never commit `.env` or real credentials to Git.

### 6. Run the application

```cmd
uvicorn app.main:app --reload
```

The development server will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

Alternative documentation:

```text
http://127.0.0.1:8000/redoc
```

You can use Swagger UI to inspect endpoints, submit requests, and test authentication.

## Testing

The current implementation has been manually tested through Swagger UI, including:

- Successful CRUD operations.
- Missing and invalid authentication tokens.
- Unauthorized access to another user's notes.
- Invalid request fields.
- Unexpected JSON properties.
- Missing notes and invalid resource access.

Automated pytest and FastAPI TestClient coverage is part of the remaining learning work.

## Current Limitations

- JSON file storage is used instead of a relational database.
- PostgreSQL integration is not yet implemented.
- Automated test coverage is still pending.
- Server-side session authentication is not yet implemented.
- Middleware and explicit CORS configuration require further verification.



## Learning Objectives

Through this project, the primary learning objectives are:

- Understand the HTTP request/response lifecycle.
- Build REST APIs using FastAPI.
- Understand Python backend architecture.
- Implement authentication and authorization.
- Validate untrusted input.
- Identify and prevent common API security weaknesses.
- Write automated backend and security tests.
- Develop a foundation for database-backed applications.

## Project Status

**Version:** 1.0 — Core CRUD and JWT authorization implemented.

This is an educational backend project developed for practical Python backend engineering and Application Security learning.
