from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from uuid import UUID
from typing import Optional
import time

from app.db.database import get_db
from app.models import User
from app.services.llm_service import llm_service
from app.services.cache_service import cache_service
from app.services.query_service import QueryService

router = APIRouter()

class QueryRequest(BaseModel):
    query: str
    user_id: Optional[UUID] = None
    user_name: Optional[str] = None

class QueryResponse(BaseModel):
    query: str
    answer: str
    cached: bool
    execution_time_ms: float
    query_plan: Optional[dict] = None

@router.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest, db: Session = Depends(get_db)):
    start_time = time.time()
    
    if request.user_id is not None:
        user = db.query(User).filter(User.id == request.user_id).first()
    elif request.user_name:
        user = db.query(User).filter(User.name == request.user_name).first()
    else:
        raise HTTPException(status_code=400, detail="Provide user_id or user_name in the request")

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_id = str(user.id)
    
    cached_result = cache_service.get(user_id, request.query)
    if cached_result:
        execution_time = (time.time() - start_time) * 1000
        return QueryResponse(
            query=request.query,
            answer=cached_result["answer"],
            cached=True,
            execution_time_ms=round(execution_time, 2),
            query_plan=cached_result.get("query_plan")
        )
    
    print(f"Analyzing query for {user.name}...")
    query_plan = llm_service.analyze_query(request.query, user_id)
    
    print(f"Processing query...")
    query_service = QueryService(db)
    data = query_service.execute_query(user_id, query_plan)
    
    if query_plan.get("intent") == "write":
        if data.get("success"):
            answer = f"{data['message']}"
        else:
            answer = f"Failed: {data.get('error', 'Unknown error')}"
    else:
        print(f"Generating response...")
        answer = llm_service.generate_response(request.query, data)
    
    cache_data = {
        "answer": answer,
        "query_plan": query_plan
    }
    cache_service.set(user_id, request.query, cache_data)
    
    execution_time = (time.time() - start_time) * 1000
    
    return QueryResponse(
        query=request.query,
        answer=answer,
        cached=False,
        execution_time_ms=round(execution_time, 2),
        query_plan=query_plan
    )

@router.get("/cache/stats")
async def cache_stats():
    is_healthy = cache_service.health_check()
    return {
        "redis_healthy": is_healthy,
        "cache_enabled": cache_service.enabled,
        "ttl_seconds": cache_service.ttl
    }