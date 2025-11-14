import axios from 'axios';
import { TransactionData, PredictionResponse, ModelStats, BatchPredictionResult } from '../types';

// Use relative path so CRA dev server proxy (package.json "proxy") forwards to backend
const API_BASE_URL = '';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fraudDetectionAPI = {
  // Health check
  async healthCheck(): Promise<{ status: string; model_loaded: boolean }> {
    const response = await api.get('/health');
    return response.data;
  },

  // Predict fraud for a single transaction
  async predictFraud(transaction: TransactionData): Promise<PredictionResponse> {
    const response = await api.post('/predict', transaction);
    return response.data;
  },

  // Get model statistics
  async getModelStats(): Promise<ModelStats> {
    const response = await api.get('/stats');
    return response.data;
  },

  // Batch prediction for multiple transactions
  async batchPredict(transactions: TransactionData[]): Promise<{ results: BatchPredictionResult[]; total_transactions: number }> {
    const response = await api.post('/batch_predict', transactions);
    return response.data;
  },
};

export default fraudDetectionAPI;

