import redis
import json
import hashlib
from typing import Optional
from app.core.config import settings

class CacheService:
    def __init__(self):
        self.redis_client = redis.from_url(
            settings.get_redis_url(),
            decode_responses=True
        )
        self.ttl = settings.CACHE_TTL
        self.enabled = settings.CACHE_ENABLED
        
    def _generate_cache_key(self, user_id: str, query: str) -> str:
        query_hash = hashlib.md5(query.lower().encode()).hexdigest()
        return f"query:{user_id}:{query_hash}"
    
    def get(self, user_id: str, query: str) -> Optional[dict]:
        if not self.enabled:
            return None
        
        try:
            cache_key = self._generate_cache_key(user_id, query)
            cached_data = self.redis_client.get(cache_key)
            
            if cached_data:
                print(f"cache hit for user {user_id}")
                return json.loads(cached_data)
            
            print(f"ache miss for user {user_id}")
            return None
        except Exception as e:
            print(f"cache get error: {e}")
            return None
        
    def set(self, user_id: str, query: str, data: dict) -> bool:
        if not self.enabled:
            return False
        
        try:
            cache_key = self._generate_cache_key(user_id, query)
            self.redis_client.setex(
                cache_key,
                self.ttl,
                json.dumps(data)
            )
            print(f"cached result for user {user_id}")
            return True
        except Exception as e:
            print(f"cache set error: {e}")
            return False
        
    def invalidate(self, user_id: str) -> bool:
        try:
            pattern = f"query:{user_id}:*"
            keys = self.redis_client.keys(pattern)
            if keys:
                self.redis_client.delete(*keys)
                print(f"Invalidated {len(keys)} cache entries for user {user_id}")
            return True
        except Exception as e:
            print(f"cache invalidate error: {e}")
            return False
    
    def health_check(self) -> bool:
        try:
            return self.redis_client.ping()
        except:
            return False

cache_service = CacheService()
