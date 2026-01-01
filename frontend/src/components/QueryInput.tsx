import { useState } from 'react';

interface Props {
  onSubmit: (query: string) => void;
  loading: boolean;
}

export default function QueryInput({ onSubmit, loading }: Props) {
  const [query, setQuery] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim()) {
      onSubmit(query);
      setQuery('');
    }
  };

  return (
    <div style={{ padding: '20px' }} >
      <form onSubmit={handleSubmit}>
        <label>
          Ask a question:
        </label>
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="e.g., What's my total spending on food?"
          disabled={loading}
          style={{ 
            padding: '8px', 
            marginTop: '5px', 
            width: '500px' 
          }}
        />
        <button 
          type="submit"
          disabled={loading}
          style={{ 
            padding: '8px 16px',
            marginLeft: '10px'
          }}
        >
          {loading ? 'Processing...' : 'Submit'}
        </button>
      </form>
    </div>
  );
}