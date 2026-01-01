from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from sqlalchemy.orm import Session

from app.core.config import settings
from app.schemas import UserResponse
from app.db.database import get_db
from app.models import User
from app.api.endpoints import query, users

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(query.router, prefix=settings.API_V1_PREFIX, tags=["Query"])
app.include_router(users.router, prefix=settings.API_V1_PREFIX, tags=["Users"])

@app.get("/")
async def root():
    return {
        "message": "twigg financial api",
        "version": "1.0.0",
        "status": "running"
    }   
    
@app.get("/health")
async def health_check():
    from app.services.cache_service import cache_service
    
    redis_healthy = cache_service.health_check()
    return { "status" : "healthy", "redis": "connected" if redis_healthy else "disconnected" }

@app.get("/api/users", response_model=List[UserResponse])
async def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

@app.on_event("startup")
async def startup_event():
    from app.db.seed_data import create_seed_data
    print("start application")
    create_seed_data()
    print("application now ready.")
    
    