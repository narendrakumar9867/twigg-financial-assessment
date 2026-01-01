import axios from "axios";
import type { User, QueryRequest, QueryResponse, CacheStatus } from '../types';

const API_BASE_URL = 'http://localhost:8000/api';

export const api = {
    getUsers: async (): Promise<User[]> => {
        const response = await axios.get(`${API_BASE_URL}/users`);
        return response.data;
    },

    sendQuery: async (request: QueryRequest): Promise<QueryResponse> => {
        const response = await axios.post(`${API_BASE_URL}/query`, request);
        return response.data;
    },

    getCacheStatus: async (): Promise<CacheStatus> => {
        const response = await axios.get(`${API_BASE_URL}/cache/stats`);
        return response.data;
    }
};