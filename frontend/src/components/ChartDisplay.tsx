import React, { useEffect, useRef } from 'react';
import { Chart, registerables } from 'chart.js';

// Register Chart.js components
Chart.register(...registerables);

interface ChartDisplayProps {
  chartData: {
    type: string;
    title: string;
    data: any;
    options?: any;
    message?: string;
  };
}

export default function ChartDisplay({ chartData }: ChartDisplayProps) {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const chartInstance = useRef<Chart | null>(null);

  useEffect(() => {
    if (!canvasRef.current || !chartData.data || !chartData.data.datasets) {
      return;
    }

    // Destroy previous chart instance
    if (chartInstance.current) {
      chartInstance.current.destroy();
    }

    // Create new chart
    const ctx = canvasRef.current.getContext('2d');
    if (!ctx) return;

    chartInstance.current = new Chart(ctx, {
      type: chartData.type as any,
      data: chartData.data,
      options: {
        responsive: true,
        maintainAspectRatio: true,
        ...chartData.options
      }
    });

    return () => {
      if (chartInstance.current) {
        chartInstance.current.destroy();
      }
    };
  }, [chartData]);

  if (chartData.message) {
    return (
      <div className="chart-placeholder">
        <p>{chartData.message}</p>
      </div>
    );
  }

  return (
    <div className="chart-container">
      <h4 className="chart-title">{chartData.title}</h4>
      <div className="chart-canvas-wrapper">
        <canvas ref={canvasRef} />
      </div>
    </div>
  );
}
