# Secure Notes API

A secure RESTful Notes Management API built using **Python 3.13, FastAPI, Pydantic v2, and JWT authentication**.

This project demonstrates backend engineering fundamentals and practical Application Security concepts, including authentication, authorization, input validation, secure configuration, API security testing, and user-specific resource access.

It is developed as a hands-on learning project toward becoming an **Application Security Engineer**, with a future focus on Cloud Security.

## Project Overview

The Secure Notes API allows authenticated users to create, retrieve, update, list, and delete their personal notes.

Each note belongs to a specific authenticated user. Users cannot access, modify, or delete notes owned by other users.

The application follows a layered backend architecture:

**Client → Router → Authentication / Authorization → Service → Repository → JSON Storage**

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend programming |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pydantic v2 | Request and response validation |
| PyJWT | JWT creation and verification |
| python-dotenv | Environment variable loading |
| JSON | Initial data persistence |
| pytest | Automated testing |
| HTTPX | HTTP client for API testing |
| pip-audit | Python dependency vulnerability scanning |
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
├── repo_test.py
├── service_test.py
├── api_test.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** The actual `.env` file, virtual environment, Python cache, and local JSON data are excluded from Git where appropriate.

## Features Implemented

### 1. Notes Management (CRUD)

- Create a note.
- Retrieve all notes belonging to the authenticated user.
- Retrieve an individual note by ID.
- Update an existing note.
- Delete an existing note.
- Support pagination through `limit` and `skip` query parameters.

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
- Return a consistent `404 Not Found` response for nonexistent and inaccessible resources.

### 4. Input Validation

- Use Pydantic v2 models for request and response validation.
- Enforce title and content length restrictions.
- Reject unexpected JSON properties using `ConfigDict(extra="forbid")`.
- Prevent clients from assigning their own note ownership through request schemas.
- Validate query parameters using FastAPI's `Query`.

### 5. Layered Architecture

- **Router:** Handles HTTP requests, responses and dependencies.
- **Authentication:** Verifies JWT tokens.
- **Authorization:** Enforces resource ownership.
- **Service:** Implements business logic and access-control checks.
- **Repository:** Handles JSON file persistence.

### 6. Middleware and Error Handling

- Request logging using Python's logging module.
- Unique request ID generation using UUID.
- Request correlation through the `X-Request-ID` response header.
- Global exception handling.
- Generic error responses to prevent internal implementation details from leaking to clients.

### 7. CORS and Security Headers

- Explicit CORS origin configuration.
- Restricted HTTP methods and allowed headers.
- `X-Content-Type-Options: nosniff`.
- `X-Frame-Options: DENY`.
- Request ID response header for operational traceability.

### 8. Environment and Dependency Security

- Store application secrets outside Python source code.
- Use `.env` for local development configuration.
- Maintain `.env.example` as a safe configuration template.
- Exclude sensitive configuration from Git.
- Pin Python dependency versions through `requirements.txt`.
- Use `pip-audit` to check dependencies for known vulnerabilities.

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

### Pagination

The notes listing endpoint supports:

```http
GET /notes/?limit=10&skip=0
```

- `limit`: Maximum number of notes returned (1–100).
- `skip`: Number of notes to skip (minimum 0).

### Authentication Header

Protected endpoints expect:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Security Considerations

This project applies several important Application Security principles.

| Security concept | Implementation |
|---|---|
| Authentication | JWT signature and expiration verification |
| Authorization | Server-side ownership checks |
| BOLA / IDOR prevention | Users can only access their own notes |
| Mass assignment prevention | Reject unexpected request fields |
| Input validation | Pydantic schemas and field constraints |
| Token security | HS256 signature verification and expiration |
| Information disclosure prevention | Consistent 404 responses for inaccessible notes |
| Error handling | Generic client-facing 500 responses |
| Secret management | Environment-based configuration |
| Dependency security | Version pinning and vulnerability scanning |
| CORS | Explicit cross-origin configuration |

All user-provided input is treated as untrusted. Authorization decisions are enforced on the backend rather than relying on frontend restrictions.

## Installation and Setup

### Prerequisites

- Python 3.13 or a compatible Python version.
- Git.
- Windows CMD, or another terminal capable of running Python commands.

### 1. Clone the repository

```cmd
git clone YOUR_GITHUB_REPOSITORY_URL
cd notes_app
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### 2. Create a virtual environment

```cmd
python -m venv env
```

### 3. Activate the environment

For Windows CMD:

```cmd
env\Scripts\activate.bat
```

### 4. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a local `.env` file from the provided template:

```cmd
copy .env.example .env
```

Generate a secure random JWT secret:

```cmd
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Open `.env` and configure the generated secret:

```env
APP_ENV=development
SECRET_KEY=replace_with_your_generated_secret
```

**Important:**

- Never commit `.env`.
- Never share your actual JWT secret.
- Do not use a hardcoded fallback secret.
- Keep `.env.example` free of real credentials.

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

Use Swagger UI to inspect endpoints, submit requests, and test authentication.

## Testing

The project includes repository, service-layer, and API-level testing.

Run the complete pytest suite from the project root:

```cmd
python -m pytest -v
```

The tests cover areas including:

- Repository operations.
- Service-layer CRUD operations.
- User ownership enforcement.
- Missing and invalid authentication tokens.
- Valid JWT authentication.
- API-level resource access restrictions.
- Cross-owner retrieval, update, and deletion prevention.

### Additional checks

Check dependency consistency:

```cmd
python -m pip check
```

Scan installed Python dependencies:

```cmd
pip-audit
```

Check Python syntax:

```cmd
python -m compileall app
```

## Development and Security Practices

The project follows these development practices:

- Use a virtual environment to isolate project dependencies.
- Keep secrets outside source code.
- Maintain a safe `.env.example` template.
- Exclude local secrets and unnecessary files through `.gitignore`.
- Validate untrusted input.
- Enforce authorization on the server.
- Test security controls through automated tests.
- Review third-party dependencies for known vulnerabilities.

## Current Limitations

- JSON file storage is used instead of a relational database.
- PostgreSQL integration is not yet implemented.
- Database migrations are not yet implemented.
- The project is currently a development-stage API and has not been hardened for production deployment.
- Production deployment, HTTPS configuration, and production secret management remain future work.

## Upcoming Development

The next development phase focuses on database integration and database security.

Planned improvements:

1. PostgreSQL integration.
2. Python database connectivity using psycopg.
3. Parameterized SQL queries.
4. SQL injection prevention.
5. Migration from JSON storage to PostgreSQL.
6. Database-level testing.
7. Improved API integration and testing.

## Learning Objectives

Through this project, the primary learning objectives are:

- Understand the HTTP request/response lifecycle.
- Build REST APIs using FastAPI.
- Understand Python backend architecture.
- Implement authentication and authorization.
- Prevent common API security weaknesses.
- Validate untrusted input.
- Manage application secrets securely.
- Perform dependency vulnerability scanning.
- Write automated backend and security tests.
- Develop a foundation for database-backed applications.

## Project Status

**Version:** 1.0 — Core CRUD, JWT authentication, ownership-based authorization, and Week 1 backend security foundations implemented.

**Current development phase:** Week 2 — PostgreSQL and Database Security.

This is an educational backend project developed to build practical Python backend engineering and Application Security skills.

