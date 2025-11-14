import React, { useState } from 'react';
import { CreditCard, DollarSign, Clock, AlertTriangle } from 'lucide-react';
import { TransactionData } from '../types';

interface TransactionFormProps {
  onSubmit: (transaction: TransactionData) => void;
  isLoading: boolean;
}

const TransactionForm: React.FC<TransactionFormProps> = ({ onSubmit, isLoading }) => {
  const [formData, setFormData] = useState<Partial<TransactionData>>({
    Time: 0,
    Amount: 0,
  });

  const handleInputChange = (field: keyof TransactionData, value: number) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const generateRandomTransaction = () => {
    const randomTransaction: TransactionData = {
      Time: Math.random() * 172800, // Random time within 48 hours
      Amount: Math.random() * 1000, // Random amount up to $1000
      V1: (Math.random() - 0.5) * 4,
      V2: (Math.random() - 0.5) * 4,
      V3: (Math.random() - 0.5) * 4,
      V4: (Math.random() - 0.5) * 4,
      V5: (Math.random() - 0.5) * 4,
      V6: (Math.random() - 0.5) * 4,
      V7: (Math.random() - 0.5) * 4,
      V8: (Math.random() - 0.5) * 4,
      V9: (Math.random() - 0.5) * 4,
      V10: (Math.random() - 0.5) * 4,
      V11: (Math.random() - 0.5) * 4,
      V12: (Math.random() - 0.5) * 4,
      V13: (Math.random() - 0.5) * 4,
      V14: (Math.random() - 0.5) * 4,
      V15: (Math.random() - 0.5) * 4,
      V16: (Math.random() - 0.5) * 4,
      V17: (Math.random() - 0.5) * 4,
      V18: (Math.random() - 0.5) * 4,
      V19: (Math.random() - 0.5) * 4,
      V20: (Math.random() - 0.5) * 4,
      V21: (Math.random() - 0.5) * 4,
      V22: (Math.random() - 0.5) * 4,
      V23: (Math.random() - 0.5) * 4,
      V24: (Math.random() - 0.5) * 4,
      V25: (Math.random() - 0.5) * 4,
      V26: (Math.random() - 0.5) * 4,
      V27: (Math.random() - 0.5) * 4,
      V28: (Math.random() - 0.5) * 4,
    };
    
    setFormData(randomTransaction);
  };

  const generateSuspiciousTransaction = async () => {
    try {
  const response = await fetch('/generate-suspicious');
      const data = await response.json();
      setFormData(data.transaction);
    } catch (error) {
      console.error('Error generating suspicious transaction:', error);
      // Fallback to manual generation
      generateRandomTransaction();
    }
  };

  const generateNormalTransaction = async () => {
    try {
  const response = await fetch('/generate-normal');
      const data = await response.json();
      setFormData(data.transaction);
    } catch (error) {
      console.error('Error generating normal transaction:', error);
      // Fallback to manual generation
      generateRandomTransaction();
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.Time !== undefined && formData.Amount !== undefined) {
      onSubmit(formData as TransactionData);
    }
  };

  return (
    <div className="card p-6">
      <div className="flex items-center space-x-2 mb-6">
        <CreditCard className="h-6 w-6 text-primary-600" />
        <h2 className="text-xl font-semibold text-gray-800">Transaction Details</h2>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              <Clock className="inline h-4 w-4 mr-1" />
              Time (seconds)
            </label>
            <input
              type="number"
              step="0.01"
              value={formData.Time || ''}
              onChange={(e) => handleInputChange('Time', parseFloat(e.target.value) || 0)}
              className="input-field"
              placeholder="Enter transaction time"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              <DollarSign className="inline h-4 w-4 mr-1" />
              Amount ($)
            </label>
            <input
              type="number"
              step="0.01"
              value={formData.Amount || ''}
              onChange={(e) => handleInputChange('Amount', parseFloat(e.target.value) || 0)}
              className="input-field"
              placeholder="Enter transaction amount"
            />
          </div>
        </div>

        <div className="bg-gray-50 p-4 rounded-lg">
          <div className="flex items-center space-x-2 mb-3">
            <AlertTriangle className="h-5 w-5 text-warning-500" />
            <span className="text-sm font-medium text-gray-700">PCA Features (V1-V28)</span>
          </div>
          <p className="text-sm text-gray-600 mb-3">
            These features are automatically generated based on the transaction characteristics. 
            They represent the principal components of the transaction data.
          </p>
          <div className="grid grid-cols-4 md:grid-cols-8 gap-2">
            {Array.from({ length: 28 }, (_, i) => i + 1).map((num) => (
              <div key={num} className="text-center">
                <label className="block text-xs text-gray-500 mb-1">V{num}</label>
                <input
                  type="number"
                  step="0.01"
                  value={formData[`V${num}` as keyof TransactionData] || ''}
                  onChange={(e) => handleInputChange(`V${num}` as keyof TransactionData, parseFloat(e.target.value) || 0)}
                  className="w-full px-2 py-1 text-xs border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                  placeholder="0"
                />
              </div>
            ))}
          </div>
        </div>

        <div className="space-y-3">
          {/* Auto Scanner Buttons */}
          <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
            <h3 className="text-sm font-medium text-blue-800 mb-3">🔍 Auto Scanner Features</h3>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
              <button
                type="button"
                onClick={generateNormalTransaction}
                className="btn-secondary text-sm flex items-center justify-center space-x-1"
              >
                <span>✅ Generate Normal</span>
              </button>
              <button
                type="button"
                onClick={generateSuspiciousTransaction}
                className="btn-secondary text-sm flex items-center justify-center space-x-1 bg-orange-100 text-orange-800 hover:bg-orange-200"
              >
                <span>⚠️ Generate Suspicious</span>
              </button>
              <button
                type="button"
                onClick={generateRandomTransaction}
                className="btn-secondary text-sm flex items-center justify-center space-x-1"
              >
                <span>🎲 Generate Random</span>
              </button>
            </div>
            <p className="text-xs text-blue-600 mt-2">
              Auto scanner generates transactions with realistic fraud patterns instead of random ones
            </p>
          </div>

          {/* Main Action Button */}
          <button
            type="submit"
            disabled={isLoading}
            className="btn-primary w-full flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isLoading ? (
              <>
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                <span>Analyzing Transaction...</span>
              </>
            ) : (
              <>
                <AlertTriangle className="h-4 w-4" />
                <span>Detect Fraud</span>
              </>
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default TransactionForm;

