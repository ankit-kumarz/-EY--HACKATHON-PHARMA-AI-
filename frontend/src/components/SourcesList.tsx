import React, { useState } from 'react';
import { ExternalLink, ChevronDown, ChevronUp } from 'lucide-react';

interface Source {
  name: string;
  type: string;
  url?: string;
}

interface SourcesListProps {
  agentOutputs: Record<string, any>;
}

export default function SourcesList({ agentOutputs }: SourcesListProps) {
  const [isExpanded, setIsExpanded] = useState(true);

  // Generate sources from agent outputs
  const generateSources = (): Source[] => {
    const sources: Source[] = [];
    
    if (agentOutputs.iqvia_insights) {
      sources.push({
        name: 'IQVIA Market Intelligence',
        type: 'Market Data',
        url: '#'
      });
    }
    
    if (agentOutputs.patent_landscape) {
      sources.push({
        name: 'USPTO Patent Database',
        type: 'Patent Analysis',
        url: '#'
      });
    }
    
    if (agentOutputs.clinical_trials) {
      sources.push({
        name: 'ClinicalTrials.gov',
        type: 'Clinical Data',
        url: '#'
      });
    }
    
    if (agentOutputs.exim_trends) {
      sources.push({
        name: 'EXIM Trade Intelligence',
        type: 'Supply Chain',
        url: '#'
      });
    }
    
    if (agentOutputs.web_intelligence) {
      sources.push({
        name: 'Medical Literature & News',
        type: 'Publications',
        url: '#'
      });
    }
    
    if (agentOutputs.internal_knowledge) {
      sources.push({
        name: 'Internal Research Database',
        type: 'Proprietary Data',
        url: '#'
      });
    }

    return sources;
  };

  const sources = generateSources();

  if (sources.length === 0) return null;

  return (
    <div className="sources-section">
      <button 
        className="sources-header"
        onClick={() => setIsExpanded(!isExpanded)}
      >
        <h3 className="sources-title">
          <span className="sources-icon">📚</span>
          Sources ({sources.length})
        </h3>
        {isExpanded ? <ChevronUp size={18} /> : <ChevronDown size={18} />}
      </button>

      {isExpanded && (
        <div className="sources-grid">
          {sources.map((source, idx) => (
            <a
              key={idx}
              href={source.url || '#'}
              className="source-card"
              target="_blank"
              rel="noopener noreferrer"
            >
              <div className="source-content">
                <div className="source-name">{source.name}</div>
                <div className="source-type">{source.type}</div>
              </div>
              <ExternalLink size={14} className="source-link-icon" />
            </a>
          ))}
        </div>
      )}
    </div>
  );
}
