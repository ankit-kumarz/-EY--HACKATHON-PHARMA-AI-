import React from 'react';
import { FileText } from 'lucide-react';
import type { ReportData } from '../types';

interface ReportPreviewProps {
  report: ReportData;
  onDownload: () => void;
}

export default function ReportPreview({ report, onDownload }: ReportPreviewProps) {
  return (
    <div className="report-preview-card">
      <div className="report-header">
        <div className="report-title-section">
          <FileText size={24} />
          <div>
            <h3 className="report-title">{report.title}</h3>
            <p className="report-subtitle">Innovation Story Report</p>
          </div>
        </div>
        <button onClick={onDownload} className="download-button">
          Download Report
        </button>
      </div>

      <div className="report-content">
        <div className="executive-summary">
          <h4 className="report-section-title">Executive Summary</h4>
          <p className="summary-paragraph">{report.executive_summary}</p>
        </div>

        <div className="report-sections-grid">
          {Object.entries(report.sections).map(([key, section]) => (
            <div key={key} className="report-section-card">
              <h5 className="section-name">
                {key.replace(/_/g, ' ').split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ')}
              </h5>
              <div className="section-preview">
                {typeof section === 'string' ? (
                  <p>{section}</p>
                ) : Array.isArray(section) ? (
                  <ul>
                    {section.slice(0, 3).map((item, idx) => (
                      <li key={idx}>{typeof item === 'string' ? item : JSON.stringify(item)}</li>
                    ))}
                  </ul>
                ) : (
                  <pre>{JSON.stringify(section, null, 2).slice(0, 200)}...</pre>
                )}
              </div>
            </div>
          ))}
        </div>

        {report.risk_assessment && (
          <div className="risk-section">
            <h4 className="report-section-title">Risk Assessment</h4>
            <div className="risk-rating">
              Overall Risk: <strong>{report.risk_assessment.overall_risk_rating}</strong>
            </div>
          </div>
        )}

        {report.strategic_recommendation && (
          <div className="recommendation-section">
            <h4 className="report-section-title">Strategic Recommendation</h4>
            <p className="recommendation-text">{report.strategic_recommendation}</p>
          </div>
        )}
      </div>
    </div>
  );
}
