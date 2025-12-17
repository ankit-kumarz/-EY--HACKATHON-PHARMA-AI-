import React from 'react';
import { ChevronDown, AlertCircle } from 'lucide-react';
import type { AgentOutput } from '../types';

interface AgentOutputCardProps {
  agent: AgentOutput;
  isExpanded: boolean;
  onToggle: () => void;
}

export default function AgentOutputCard({ agent, isExpanded, onToggle }: AgentOutputCardProps) {
  const getAgentIcon = (name: string) => {
    const icons: Record<string, string> = {
      iqvia_insights: '📊',
      patent_landscape: '📜',
      clinical_trials: '🧬',
      exim_trends: '📦',
      web_intelligence: '🔍',
      internal_knowledge: '🔐'
    };
    return icons[name] || '🤖';
  };

  const getAgentColor = (name: string) => {
    const colors: Record<string, string> = {
      iqvia_insights: 'rgb(59, 130, 246)',
      patent_landscape: 'rgb(139, 92, 246)',
      clinical_trials: 'rgb(16, 185, 129)',
      exim_trends: 'rgb(245, 158, 11)',
      web_intelligence: 'rgb(236, 72, 153)',
      internal_knowledge: 'rgb(75, 85, 99)'
    };
    return colors[name] || 'rgb(59, 130, 246)';
  };

  return (
    <div
      className="agent-card"
      style={{ borderLeftColor: getAgentColor(agent.agent_name) }}
    >
      <button
        className="agent-header"
        onClick={onToggle}
        style={{ cursor: 'pointer' }}
      >
        <div className="agent-title-section">
          <span className="agent-icon" style={{ fontSize: '1.5rem' }}>
            {getAgentIcon(agent.agent_name)}
          </span>
          <div>
            <h4 className="agent-name">
              {agent.agent_name.replace(/_/g, ' ').split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ')}
            </h4>
            <p className="agent-status">
              {agent.status === 'completed' ? '✓ Completed' : agent.status === 'error' ? '✗ Error' : '⏳ Processing'}
            </p>
          </div>
        </div>
        <ChevronDown
          size={20}
          className="agent-toggle"
          style={{
            transform: isExpanded ? 'rotate(180deg)' : 'rotate(0deg)',
            transition: 'transform 0.2s'
          }}
        />
      </button>

      {isExpanded && (
        <div className="agent-content">
          {agent.error && (
            <div className="agent-error">
              <AlertCircle size={16} />
              <span>{agent.error}</span>
            </div>
          )}

          {Object.entries(agent.data).length > 0 && (
            <div className="agent-data">
              {Object.entries(agent.data).map(([key, value]) => (
                <div key={key} className="data-item">
                  <span className="data-key">{key.replace(/_/g, ' ')}</span>
                  <span className="data-value">
                    {typeof value === 'object' ? JSON.stringify(value) : String(value)}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
