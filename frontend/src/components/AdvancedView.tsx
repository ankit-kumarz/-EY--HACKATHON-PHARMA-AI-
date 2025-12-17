import React, { useState } from 'react';
import { ChevronDown, ChevronUp, Download } from 'lucide-react';
import AgentOutputCard from './AgentOutputCard';
import ReportPreview from './ReportPreview';
import type { QueryResponse } from '../types';

interface AdvancedViewProps {
  response: QueryResponse;
  onDownload: () => void;
}

export default function AdvancedView({ response, onDownload }: AdvancedViewProps) {
  const [showAgents, setShowAgents] = useState(false);
  const [showReport, setShowReport] = useState(false);
  const [expandedAgents, setExpandedAgents] = useState<Set<string>>(new Set());

  const toggleAgent = (agentName: string) => {
    const newExpanded = new Set(expandedAgents);
    if (newExpanded.has(agentName)) {
      newExpanded.delete(agentName);
    } else {
      newExpanded.add(agentName);
    }
    setExpandedAgents(newExpanded);
  };

  return (
    <div className="advanced-view">
      {/* Show Analysis by Agent */}
      <div className="advanced-section">
        <button
          className="advanced-toggle"
          onClick={() => setShowAgents(!showAgents)}
        >
          <div className="toggle-left">
            <span className="toggle-icon">🔬</span>
            <div>
              <h3 className="toggle-title">View Analysis by Agent</h3>
              <p className="toggle-subtitle">
                See detailed breakdown from each research agent
              </p>
            </div>
          </div>
          {showAgents ? <ChevronUp size={20} /> : <ChevronDown size={20} />}
        </button>

        {showAgents && (
          <div className="advanced-content">
            <div className="agents-grid">
              {Object.entries(response.agent_outputs).map(([key, agent]) => (
                <AgentOutputCard
                  key={key}
                  agent={agent}
                  isExpanded={expandedAgents.has(key)}
                  onToggle={() => toggleAgent(key)}
                />
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Show Detailed Report */}
      {response.report_data && (
        <div className="advanced-section">
          <button
            className="advanced-toggle"
            onClick={() => setShowReport(!showReport)}
          >
            <div className="toggle-left">
              <span className="toggle-icon">📄</span>
              <div>
                <h3 className="toggle-title">View Detailed Report</h3>
                <p className="toggle-subtitle">
                  Complete strategic report with risk assessment
                </p>
              </div>
            </div>
            {showReport ? <ChevronUp size={20} /> : <ChevronDown size={20} />}
          </button>

          {showReport && (
            <div className="advanced-content">
              <ReportPreview
                report={response.report_data}
                onDownload={onDownload}
              />
            </div>
          )}
        </div>
      )}

      {/* Download PDF Button */}
      <div className="download-section">
        <button className="download-pdf-btn" onClick={onDownload}>
          <Download size={18} />
          <span>Download Complete Report (PDF)</span>
        </button>
      </div>
    </div>
  );
}
