import uuid
import logging
logging.basicConfig(level=logging.INFO)

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.schemas import NoteCreate,NoteResponse
from app.routers import notes
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI(
    title="Notes API",
    description="A secure Notes Management API",
    version="1.0.0"
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logging.exception("Unhandled application exception")

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

@app.middleware("http")
async def log_requests(request, call_next):
    request_id = str(uuid.uuid4())

    logging.info(f"[{request_id}] Incoming request: {request.method} {request.url}")

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"

    logging.info(f"[{request_id}] Response status: {response.status_code}")
    return response

app.include_router(notes.router)

@app.get("/")
def home():
    return{
        "message":"Welcome to Notes API"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }

