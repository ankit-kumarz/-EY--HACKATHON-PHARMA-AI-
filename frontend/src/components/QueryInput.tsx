import React, { useState } from 'react';
import { Send, Loader } from 'lucide-react';
import '../styles/QueryInput.css';

interface QueryInputProps {
  onSubmit: (query: string, molecule?: string, indication?: string) => void;
  loading: boolean;
  country: string;
}

export default function QueryInput({ onSubmit, loading, country }: QueryInputProps) {
  const [query, setQuery] = useState('');
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [molecule, setMolecule] = useState('');
  const [indication, setIndication] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim()) {
      onSubmit(query, molecule || undefined, indication || undefined);
      setQuery('');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="query-input-form">
      <div className="query-input-wrapper">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search molecules, diseases, market trends, clinical data..."
          className="query-input"
          disabled={loading}
          autoFocus
        />
        <button
          type="submit"
          disabled={loading || !query.trim()}
          className="query-submit-button"
        >
          {loading ? <Loader size={20} className="spinner" /> : <Send size={20} />}
        </button>
      </div>

      {/* Advanced Options */}
      <button
        type="button"
        onClick={() => setShowAdvanced(!showAdvanced)}
        className="advanced-toggle"
      >
        {showAdvanced ? '✕ Hide Options' : '+ Advanced Options'}
      </button>

      {showAdvanced && (
        <div className="advanced-options">
          <input
            type="text"
            value={molecule}
            onChange={(e) => setMolecule(e.target.value)}
            placeholder="Drug/Molecule (optional)"
            className="advanced-input"
          />
          <input
            type="text"
            value={indication}
            onChange={(e) => setIndication(e.target.value)}
            placeholder="Medical Indication (optional)"
            className="advanced-input"
          />
        </div>
      )}
    </form>
  );
}
