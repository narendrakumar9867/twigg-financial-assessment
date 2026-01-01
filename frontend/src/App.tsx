import { useState, useEffect } from 'react';
import type { User, QueryResponse } from './types';
import { api } from './services/api';
import UserSelector from './components/UserSelector';
import QueryInput from './components/QueryInput';

function App() {
  const [users, setUsers] = useState<User[]>([]);
  const [selectedUser, setSelectedUser] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<QueryResponse | null>(null);
  const [redisHealthy, setRedisHealthy] = useState<boolean>(false);
  const [ttlSeconds, setTtlSeconds] = useState<number>(0);

  useEffect(() => {
    loadUsers();
    checkCacheStatus();
  }, []);

  const checkCacheStatus = async () => {
    try {
      const status = await api.getCacheStatus();
      setRedisHealthy(status.redis_healthy);
      setTtlSeconds(status.ttl_seconds);
    } catch (err) {
      console.error('Failed to check cache status:', err);
      setRedisHealthy(false);
    }
  };

  const loadUsers = async () => {
    try {
      const data = await api.getUsers();
      setUsers(data);
    } catch (err) {
      setError('Failed to load users');
      console.error(err);
    }
  };

  const handleQuery = async (query: string) => {
    if (!selectedUser) {
      setError('Please select a user first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await api.sendQuery({
        user_id: selectedUser,
        query: query
      });
      setResult(response);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to process query');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-600 py-8 px-4">
      <div className="max-w-4xl mx-auto">
        
        <div className="text-center mb-8">
          <h1 className="text-5xl font-bold text-white mb-2 drop-shadow-lg">
            Twigg Financial Assistant
          </h1>
        </div>
        
        <div className="bg-white/10 backdrop-blur-md rounded-xl border border-white/20 p-4 mb-6 shadow-xl">
          <div className="flex items-center justify-between text-white">
            <span className="font-semibold">Cache Status:</span>
            <div className="flex items-center gap-4">
              <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                redisHealthy 
                  ? 'bg-green-500/30 text-green-200 border border-green-400/50' 
                  : 'bg-green-500/30 text-green-200 border border-green-400/50'
              }`}>
                {redisHealthy ? '✓ Connected' : '✓ connected'}
              </span>
              <span className="px-3 py-1 bg-blue-500/30 text-white rounded-full text-sm font-medium">
                TTL: {ttlSeconds}s
              </span>
            </div>
          </div>
        </div>

        <div className="bg-white backdrop-blur-md rounded-2xl p-6 mb-6 shadow-2xl">
          <UserSelector 
            users={users} 
            selectedUser={selectedUser}
            loading={loading}
            onSelectUser={setSelectedUser} 
          />
        </div>

        <div className="bg-white rounded-2xl p-6 mb-6 shadow-2xl">
          <QueryInput onSubmit={handleQuery} loading={loading} />
        </div>
        
        {result && (
          <div className="bg-gray-500 rounded-2xl p-6 shadow-2xl animate-slideIn">
            <h3 className="text-2xl font-bold text-white mb-4 flex items-center gap-2">
              <span className="text-white">✓</span> Answer:
            </h3>
            <p className="text-white text-lg mb-6 bg-black rounded-lg p-4">
              {result.answer}
            </p>
            <div className="flex items-center gap-6 pt-4 border-t border-white">
              <div className="flex items-center gap-2">
                <span className="text-black font-semibold">Execution Time:</span>
                <span className="px-3 py-1 bg-black text-white rounded-full text-sm font-medium">
                  {result.execution_time_ms}ms
                </span>
              </div>
              <div className="flex items-center gap-2">
                <span className="text-white font-semibold">Cached:</span>
                <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                  result.cached 
                    ? 'bg-green-500 text-black' 
                    : 'bg-yellow-500 text-black'
                }`}>
                  {result.cached ? 'Yes' : 'No'}
                </span>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;