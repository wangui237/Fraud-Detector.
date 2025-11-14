import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import TransactionForm from './components/TransactionForm';
import PredictionResult from './components/PredictionResult';
import ModelStats from './components/ModelStats';
import TransactionHistory from './components/TransactionHistory';
import { TransactionData, PredictionResponse } from './types';
import { fraudDetectionAPI } from './services/api';

function App() {
  const [prediction, setPrediction] = useState<PredictionResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'detect' | 'stats' | 'history'>('detect');
  const [transactionHistory, setTransactionHistory] = useState<any[]>([]);

  const handleTransactionSubmit = async (transaction: TransactionData) => {
    try {
      setIsLoading(true);
      setError(null);
      const result = await fraudDetectionAPI.predictFraud(transaction);
      setPrediction(result);
      
      // Add to local history
      const historyEntry = {
        timestamp: new Date().toISOString(),
        transaction: transaction,
        result: result
      };
      setTransactionHistory(prev => [historyEntry, ...prev.slice(0, 19)]); // Keep last 20
    } catch (err) {
      setError('Failed to analyze transaction. Please check if the backend is running.');
      console.error('Error predicting fraud:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const loadTransactionHistory = async () => {
    try {
    const response = await fetch('/history');
      const data = await response.json();
      setTransactionHistory(data.transactions || []);
    } catch (err) {
      console.error('Error loading transaction history:', err);
    }
  };

  useEffect(() => {
    if (activeTab === 'history') {
      loadTransactionHistory();
    }
  }, [activeTab]);

  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      
      <main className="container mx-auto px-4 py-8">
        {/* Navigation Tabs */}
        <div className="mb-8">
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8">
              <button
                onClick={() => setActiveTab('detect')}
                className={`py-2 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'detect'
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                Fraud Detection
              </button>
              <button
                onClick={() => setActiveTab('stats')}
                className={`py-2 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'stats'
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                Model Statistics
              </button>
              <button
                onClick={() => setActiveTab('history')}
                className={`py-2 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'history'
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                Transaction History
              </button>
            </nav>
          </div>
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 p-4 bg-danger-50 border border-danger-200 rounded-lg">
            <div className="flex items-center space-x-2">
              <div className="text-danger-600">
                <svg className="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
              </div>
              <span className="text-danger-800 font-medium">{error}</span>
            </div>
          </div>
        )}

        {/* Tab Content */}
        {activeTab === 'detect' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div>
              <TransactionForm onSubmit={handleTransactionSubmit} isLoading={isLoading} />
            </div>
            <div>
              <PredictionResult result={prediction} isLoading={isLoading} />
            </div>
          </div>
        )}

        {activeTab === 'stats' && (
          <ModelStats />
        )}

        {activeTab === 'history' && (
          <TransactionHistory transactions={transactionHistory} />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-8 mt-16">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="text-lg font-semibold mb-4">FraudGuard</h3>
              <p className="text-gray-400 text-sm">
                Advanced AI-powered credit card fraud detection system using machine learning algorithms.
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Features</h4>
              <ul className="text-gray-400 text-sm space-y-2">
                <li>• Real-time fraud detection</li>
                <li>• High accuracy ML models</li>
                <li>• Advanced analytics</li>
                <li>• Risk assessment</li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Technology</h4>
              <ul className="text-gray-400 text-sm space-y-2">
                <li>• React + TypeScript</li>
                <li>• Python + FastAPI</li>
                <li>• scikit-learn</li>
                <li>• Random Forest</li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-700 mt-8 pt-8 text-center text-gray-400 text-sm">
            <p>&copy; 2024 FraudGuard. Built with modern web technologies.</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;

