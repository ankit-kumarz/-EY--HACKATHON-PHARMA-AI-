import React from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

interface ViabilityScoreProps {
  viabilityData: {
    total_score: number;
    recommendation: string;
    breakdown: {
      market: number;
      patent: number;
      clinical: number;
      supply_chain: number;
    };
    strengths: string[];
    weaknesses: string[];
    confidence_level: string;
  };
}

export default function ViabilityScore({ viabilityData }: ViabilityScoreProps) {
  const {
    total_score,
    recommendation,
    breakdown,
    strengths,
    weaknesses,
    confidence_level
  } = viabilityData;

  // Determine color based on score
  const getScoreColor = (score: number): string => {
    if (score >= 75) return 'rgb(16, 185, 129)'; // Green
    if (score >= 60) return 'rgb(59, 130, 246)'; // Blue
    if (score >= 45) return 'rgb(245, 158, 11)'; // Amber
    return 'rgb(239, 68, 68)'; // Red
  };

  const getScoreIcon = (score: number) => {
    if (score >= 65) return <TrendingUp size={24} />;
    if (score >= 45) return <Minus size={24} />;
    return <TrendingDown size={24} />;
  };

  const scoreColor = getScoreColor(total_score);
  const scoreIcon = getScoreIcon(total_score);

  return (
    <div className="viability-score-card">
      {/* Main Score Display */}
      <div className="score-header">
        <div className="score-badge" style={{ borderColor: scoreColor }}>
          <div className="score-icon" style={{ color: scoreColor }}>
            {scoreIcon}
          </div>
          <div className="score-value">
            <span className="score-number" style={{ color: scoreColor }}>
              {total_score}
            </span>
            <span className="score-max">/100</span>
          </div>
        </div>
        <div className="score-info">
          <h3 className="score-title">Molecule Viability Index</h3>
          <p className="score-recommendation" style={{ color: scoreColor }}>
            {recommendation}
          </p>
          <p className="score-confidence">
            Confidence: <span>{confidence_level}</span>
          </p>
        </div>
      </div>

      {/* Score Breakdown */}
      <div className="score-breakdown">
        <h4 className="breakdown-title">Score Breakdown</h4>
        <div className="breakdown-items">
          {Object.entries(breakdown).map(([key, value]) => (
            <div key={key} className="breakdown-item">
              <div className="breakdown-header">
                <span className="breakdown-label">
                  {key.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </span>
                <span className="breakdown-value" style={{ 
                  color: getScoreColor(value)
                }}>
                  {value.toFixed(1)}
                </span>
              </div>
              <div className="breakdown-bar">
                <div 
                  className="breakdown-fill" 
                  style={{
                    width: `${value}%`,
                    backgroundColor: getScoreColor(value)
                  }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Strengths & Weaknesses */}
      <div className="score-insights">
        {strengths.length > 0 && (
          <div className="insights-section strengths">
            <h4 className="insights-title">
              <span className="insights-icon">✓</span>
              Strengths
            </h4>
            <ul className="insights-list">
              {strengths.map((strength, idx) => (
                <li key={idx}>
                  {strength.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </li>
              ))}
            </ul>
          </div>
        )}

        {weaknesses.length > 0 && (
          <div className="insights-section weaknesses">
            <h4 className="insights-title">
              <span className="insights-icon">⚠</span>
              Areas for Attention
            </h4>
            <ul className="insights-list">
              {weaknesses.map((weakness, idx) => (
                <li key={idx}>
                  {weakness.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}
