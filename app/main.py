from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import users, auth, items, transfers, admin
from app.services.background import start_background_tasks
import asyncio

app = FastAPI(title="Bug Hunt API", version="1.0.0")

# Bug: Overly permissive CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Should be specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(transfers.router, prefix="/transfers", tags=["transfers"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])


@app.on_event("startup")
async def startup_event():
    """Start background tasks on startup."""
    await start_background_tasks()


@app.get("/")
async def root():
    return {"message": "Bug Hunt API - Find and fix the bugs!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
