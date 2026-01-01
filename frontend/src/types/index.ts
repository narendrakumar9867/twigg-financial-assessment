export interface User {
    id: string;
    name: string;
    created_at: string;
}

export interface QueryRequest {
    user_id: string;
    query: string;
}

export interface QueryResponse {
    query: string;
    answer: string;
    cached: boolean;
    execution_time_ms: number;
    query_plan?: any;
}

export interface CacheStatus {
    redis_healthy: boolean;
    ttl_seconds: number;
}
