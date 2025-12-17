import axios from 'axios';
import type { QueryRequest, QueryResponse } from '../types';

const API_BASE_URL = 'http://localhost:8000';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add token to every request
client.interceptors.request.use((config) => {
  const token = localStorage.getItem('pharma_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const queryAPI = {
  async query(request: QueryRequest): Promise<QueryResponse> {
    const response = await client.post('/query', request);
    return response.data;
  },

  async getChatHistory(limit: number = 20) {
    const response = await client.get('/chat/history', {
      params: { limit }
    });
    return response.data.chats;
  },

  async saveChat(chatId: string, title: string) {
    const response = await client.post('/chat/save', null, {
      params: { chat_id: chatId, title }
    });
    return response.data;
  },

  async getAgentStatus() {
    const response = await client.get('/agents/status');
    return response.data;
  },

  async downloadReport(reportId: string) {
    const response = await client.get(`/report/download/${reportId}`);
    return response.data;
  },

  async getAnalyticsData() {
    const response = await client.get('/dashboard/analytics');
    return response.data;
  }
};

