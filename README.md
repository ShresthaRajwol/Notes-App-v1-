# Secure Notes API

A secure RESTful Notes Management application built with **Python 3.13, FastAPI, Pydantic v2, JWT authentication, and a Vanilla HTML/CSS/JavaScript frontend**.

This project demonstrates backend engineering and practical Application Security concepts, including authentication, authorization, input validation, CORS, safe DOM updates, API testing, secure configuration, and user-specific resource access.

It is developed as a hands-on learning project toward becoming an **Application Security Engineer**, with a future focus on Cloud Security.

## Project Overview

The Secure Notes application allows authenticated users to create, retrieve, list, update, and delete their personal notes through a browser-based frontend or the FastAPI Swagger UI.

Each note belongs to a specific authenticated user. Users cannot access, modify, or delete notes owned by other users.

The backend follows a layered architecture:

**Browser / API Client → Router → Authentication → Service / Authorization → Repository → JSON Storage**

The frontend communicates with the backend exclusively through HTTP API requests. It does not read or modify the JSON storage file directly.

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
| HTTPX / FastAPI TestClient | API testing |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| Vanilla JavaScript | Frontend API integration and DOM updates |
| pip-audit | Python dependency vulnerability scanning |
| Git & GitHub | Version control |
| Swagger UI | API documentation and manual testing |
| VS Code Live Server | Local frontend development server |

## Project Structure

```text
notes_app/
│
├── app/
│   ├── repositories/
│   │   └── notes_repository.py
│   ├── routers/
│   │   └── notes.py
│   ├── services/
│   │   └── notes_service.py
│   ├── auth.py
│   ├── config.py
│   ├── schemas.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── config.js
│       ├── api.js
│       ├── auth.js
│       ├── notes.js
│       └── ui.js
│
├── data/
│   └── notes.json
│
├── service_test.py
├── api_test.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

The actual `.env` file, virtual environment, Python cache, and local data are excluded from Git where appropriate.

## Features Implemented

### 1. Notes Management

- Create notes.
- Retrieve all notes belonging to the authenticated user.
- Retrieve an individual note by ID.
- Replace a note using PUT.
- Partially update a note using PATCH.
- Delete a note.
- Paginate the notes list using `limit` and `skip`.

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
- Validate PATCH input so that at least one supported field is supplied.

### 5. Layered Architecture

- **Router:** Handles HTTP requests, responses, and dependencies.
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

- Explicit CORS origin configuration for the local frontend.
- Restricted HTTP methods and allowed headers.
- `X-Content-Type-Options: nosniff`.
- `X-Frame-Options: DENY`.
- Request ID response header for operational traceability.

### 8. Frontend Integration

The frontend is a browser-based client built with HTML, CSS, and Vanilla JavaScript.

Implemented capabilities:

- Enter a JWT access token and validate it against a protected API endpoint.
- List the authenticated user's notes with pagination.
- Retrieve a note by ID.
- Create a note.
- Replace a note using PUT.
- Partially update a note using PATCH.
- Delete a note.
- Display API responses and errors.

Frontend JavaScript responsibilities:

| File | Responsibility |
|---|---|
| `config.js` | Stores the backend API base URL |
| `api.js` | Centralizes `fetch()`, request headers, JWT authorization, response parsing, and error handling |
| `auth.js` | Keeps the current access token in JavaScript memory |
| `notes.js` | Defines functions for notes API operations |
| `ui.js` | Handles form submissions, calls API functions, and updates the page |

The frontend uses DOM methods and `textContent` when displaying API-supplied values rather than inserting untrusted note content through `innerHTML`.

For this learning client, the JWT is held in JavaScript memory rather than persistent browser storage. This reduces persistence but does not make the token immune to XSS.

## API Endpoints

All `/notes` endpoints require a valid JWT access token.

| Method | Endpoint | Description | Success status |
|---|---|---|---|
| GET | `/` | Welcome message | 200 |
| GET | `/health` | Health check | 200 |
| POST | `/notes/` | Create a note | 201 |
| GET | `/notes/` | List authenticated user's notes | 200 |
| GET | `/notes/{note_id}` | Retrieve a note | 200 |
| PUT | `/notes/{note_id}` | Replace a note | 200 |
| PATCH | `/notes/{note_id}` | Partially update a note | 200 |
| DELETE | `/notes/{note_id}` | Delete a note | 204 |

### Pagination

```http
GET /notes/?limit=10&skip=0
```

- `limit`: Maximum number of notes returned (1–100).
- `skip`: Number of notes to skip (minimum 0).

### Authentication Header

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Installation and Backend Setup

### Prerequisites

- Python 3.13 or a compatible Python version.
- Git.
- Visual Studio Code.
- VS Code Live Server extension.
- Windows CMD.

### 1. Clone the repository

```cmd
git clone YOUR_GITHUB_REPOSITORY_URL
cd notes_app
```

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

```cmd
copy .env.example .env
```

Generate a secure random JWT secret:

```cmd
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Configure `.env`:

```env
APP_ENV=development
SECRET_KEY=replace_with_your_generated_secret
```

**Important:**

- Never commit `.env`.
- Never share your actual JWT secret.
- Do not use a hardcoded fallback secret.
- Keep `.env.example` free of real credentials.

### 6. Run the backend

```cmd
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Keep this CMD window running while using the frontend.

## Frontend Setup and Workflow

### 1. Start the frontend

1. Open the `notes_app` folder in VS Code.
2. Open `frontend/index.html`.
3. Right-click and select **Open with Live Server**.
4. Check the browser address bar.

Example:

```text
http://127.0.0.1:5500/frontend/index.html
```

The origin is:

```text
http://127.0.0.1:5500
```

### 2. Configure the backend URL

Open `frontend/js/config.js`:

```javascript
export const API_BASE_URL = "http://127.0.0.1:8000";
```

### 3. Configure CORS in FastAPI

The browser treats the frontend and backend as different origins because they use different ports.

In `app/main.py`, configure the existing `CORSMiddleware`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
```

Important:

- The allowed origin must exactly match the Live Server origin.
- `localhost` and `127.0.0.1` are different origins.
- Do not include `/frontend/index.html` in `allow_origins`.
- Include PATCH because the frontend uses PATCH.
- Include Authorization because the frontend sends a Bearer token.
- CORS is not authentication or authorization.
- Do not use `allow_origins=["*"]` as a shortcut.

Adapt the example to the existing middleware configuration instead of adding a second CORS middleware instance.

Save `main.py` and allow Uvicorn to reload.

### 4. Generate a development JWT

If no login endpoint has been implemented, generate a token locally for testing.

Open a second CMD window:

```cmd
cd /d E:\SEC\notes_app
env\Scripts\activate
python -c "from app.auth import create_access_token; print(create_access_token({'sub': 'user_a'}))"
```

Copy the printed token.

This generates a development token for `user_a`. It is for local testing only, not a replacement for a real login flow that verifies user credentials.

### 5. Authenticate in the frontend

1. Open the frontend through Live Server.
2. Paste the generated JWT into the JWT token field.
3. Click **Use Token**.
4. The frontend sends a protected request to validate the token.
5. Check the authentication status displayed on the page.

### 6. Test the notes operations

| Operation | Frontend action | API request |
|---|---|---|
| List notes | Submit Get Notes form | `GET /notes/` |
| Get one note | Submit a note ID | `GET /notes/{note_id}` |
| Create | Submit title and content | `POST /notes/` |
| Replace | Submit ID, title, and content | `PUT /notes/{note_id}` |
| Partial update | Submit ID and at least one field | `PATCH /notes/{note_id}` |
| Delete | Submit ID and confirm | `DELETE /notes/{note_id}` |

Use notes belonging to the authenticated token subject.

To test ownership enforcement, generate a token for another subject and verify that it cannot retrieve, update, or delete the first user's notes.

### 7. Understand the complete request flow

For example, when a user submits the Create Note form:

1. The browser receives the form submission.
2. `ui.js` prevents the default page reload and reads the form values.
3. `ui.js` calls the relevant function in `notes.js`.
4. `notes.js` calls the shared `apiRequest()` function in `api.js`.
5. `api.js` adds the `Authorization: Bearer ...` header and JSON content type.
6. The browser sends the request to FastAPI. Depending on the request, the browser may first send a CORS preflight `OPTIONS` request.
7. FastAPI's CORS middleware checks the browser origin and requested method/headers.
8. The router validates the request and JWT dependency.
9. The service applies business logic and ownership rules.
10. The repository reads or writes JSON data.
11. FastAPI returns the HTTP response.
12. The frontend parses the response and updates the page using safe DOM operations.

## Troubleshooting Frontend Requests

If the page displays `Failed to fetch`, use this checklist.

### 1. Confirm that the backend is running

Open:

```text
http://127.0.0.1:8000/docs
```

### 2. Confirm the frontend origin

Compare the browser address bar with `allow_origins` in `app/main.py`.

Example:

```text
Frontend origin: http://127.0.0.1:5500
```

### 3. Confirm the API base URL

Check `frontend/js/config.js`:

```javascript
export const API_BASE_URL = "http://127.0.0.1:8000";
```

### 4. Inspect browser developer tools

1. Press `F12`.
2. Open Console.
3. Open Network.
4. Repeat the failing action.
5. Inspect the failed request and any preceding `OPTIONS` request.

| Browser message / status | Likely area to investigate |
|---|---|
| CORS policy error | Allowed origin, method, or request headers |
| `ERR_CONNECTION_REFUSED` | Backend is stopped or API URL is incorrect |
| `401 Unauthorized` | Missing, invalid, or expired JWT |
| `404 Not Found` | Incorrect endpoint or inaccessible note |
| `405 Method Not Allowed` | HTTP method or route configuration |
| `422 Unprocessable Entity` | Request data or validation constraints |
| `500 Internal Server Error` | Backend exception; inspect Uvicorn terminal |

A CORS failure can occur before the API route is reached. Inspect the browser Network and Console tabs before changing backend code.

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Alternative documentation:

```text
http://127.0.0.1:8000/redoc
```

Use Swagger UI to inspect endpoints, submit requests, and test authentication independently of the frontend.

If an operation works in Swagger but fails in Live Server, investigate browser networking, CORS, and frontend request construction.

## Testing

Run the complete pytest suite from the project root:

```cmd
python -m pytest -v
```

The latest recorded test run during frontend integration was **29 passed**. Re-run the suite after making changes.

Tests cover:

- Service-layer operations.
- API-level CRUD behavior.
- User ownership enforcement.
- Missing and invalid authentication tokens.
- Valid JWT authentication.
- Cross-owner retrieval, update, and deletion prevention.
- PUT/PATCH behavior and deletion responses.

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

## Security Considerations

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
| CORS | Explicit development frontend origin |
| DOM XSS mitigation | Render API-provided text with `textContent` |

All user-provided input is treated as untrusted. Authorization decisions are enforced on the backend rather than relying on frontend restrictions.

CORS does not replace authentication, authorization, or CSRF protection. Frontend validation is for usability; the backend must validate every request independently.

## Current Limitations

- JSON file storage is used instead of a relational database.
- PostgreSQL integration is not yet implemented.
- Database migrations are not yet implemented.
- A production-ready user registration and credential-verification login flow is not yet documented as part of this project.
- The frontend is a development/testing client, not a production authentication interface.
- Production deployment, HTTPS configuration, production secret management, and a full session/token security review remain future work.

## Upcoming Development

The next development phase focuses on database integration and database security.

Planned improvements:

1. PostgreSQL integration.
2. Python database connectivity using psycopg.
3. Parameterized SQL queries.
4. SQL injection prevention.
5. Migration from JSON storage to PostgreSQL.
6. Database-level testing.
7. Re-test frontend integration against the database-backed API.

## Learning Objectives

- Understand the HTTP request/response lifecycle.
- Build REST APIs using FastAPI.
- Understand Python backend architecture.
- Implement authentication and authorization.
- Prevent common API security weaknesses.
- Validate untrusted input.
- Manage application secrets securely.
- Understand browser same-origin policy and CORS.
- Integrate a frontend with a REST API.
- Reduce DOM XSS risk when displaying untrusted data.
- Perform dependency vulnerability scanning.
- Write automated backend and security tests.
- Build a foundation for database-backed applications.

## Project Status

**Version:** 1.0 — Core CRUD, JWT authentication, ownership-based authorization, backend security foundations, automated API/service testing, and Vanilla JavaScript frontend integration implemented.

**Current development phase:** Week 2 — Frontend integration and verification. PostgreSQL and database security are the next planned phase.

This is an educational project developed to build practical Python backend engineering and Application Security skills.
