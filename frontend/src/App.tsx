import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './contexts/AuthContext';
import { ProtectedRoute } from './components/ProtectedRoute';
import { LoginPage } from './pages/LoginPage';
import { SignupPage } from './pages/SignupPage';
import ResearchDashboard from './pages/ResearchDashboard';
import './App.css';

function App() {
  return (
    <Router>
      <AuthProvider>
        <Routes>
          {/* 
            🔴 ROUTING DEBUG INFO:
            - Unauthenticated users → redirected to /login by ProtectedRoute
            - Authenticated users → see ResearchDashboard at /
            - ResearchDashboard has TWO views:
              1. SEARCH VIEW (when response === null) - "Accelerate Your Pharmaceutical Research"
              2. RESULTS VIEW (when response !== null) - Shows analysis with ConversationalAnswer
            
            If you're stuck on the search screen:
            - Click the red debug button in header to toggle views
            - Or make a query to trigger results view
            - Or edit the SEARCH VIEW section in ResearchDashboard.tsx (line ~200)
          */}

          {/* Public routes */}
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />

          {/* Protected routes - ProtectedRoute redirects to /login if not authenticated */}
          <Route
            path="/"
            element={
              <ProtectedRoute>
                <ResearchDashboard /> {/* Has conditional rendering: search view OR results view */}
              </ProtectedRoute>
            }
          />
          <Route
            path="/research"
            element={
              <ProtectedRoute>
                <ResearchDashboard />
              </ProtectedRoute>
            }
          />

          {/* Catch all - redirect to home */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </AuthProvider>
    </Router>
  );
}

export default App;
