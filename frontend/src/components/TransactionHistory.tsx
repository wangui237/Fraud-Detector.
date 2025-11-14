import React from 'react';
import { Clock, DollarSign, AlertTriangle, CheckCircle, XCircle } from 'lucide-react';

interface TransactionHistoryProps {
  transactions: Array<{
    timestamp: string;
    transaction: any;
    result: any;
  }>;
}

const TransactionHistory: React.FC<TransactionHistoryProps> = ({ transactions }) => {
  const getRiskIcon = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Safe':
        return <CheckCircle className="h-5 w-5 text-success-600" />;
      case 'Suspicious':
        return <AlertTriangle className="h-5 w-5 text-warning-600" />;
      case 'High Risk':
        return <XCircle className="h-5 w-5 text-danger-600" />;
      default:
        return <AlertTriangle className="h-5 w-5 text-gray-600" />;
    }
  };

  const getRiskColor = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Safe':
        return 'bg-success-50 border-success-200 text-success-800';
      case 'Suspicious':
        return 'bg-warning-50 border-warning-200 text-warning-800';
      case 'High Risk':
        return 'bg-danger-50 border-danger-200 text-danger-800';
      default:
        return 'bg-gray-50 border-gray-200 text-gray-800';
    }
  };

  const formatTimestamp = (timestamp: string) => {
    return new Date(timestamp).toLocaleString();
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="card p-6">
        <div className="flex items-center space-x-2 mb-4">
          <Clock className="h-6 w-6 text-primary-600" />
          <h2 className="text-xl font-semibold text-gray-800">Transaction History</h2>
        </div>
        <p className="text-gray-600">
          Recent fraud detection results and transaction analysis history.
        </p>
        <div className="mt-4 flex items-center space-x-4 text-sm text-gray-500">
          <span>Total Transactions: {transactions.length}</span>
          <span>•</span>
          <span>Dataset: Real Kaggle Credit Card Fraud Dataset</span>
        </div>
      </div>

      {/* Transaction List */}
      {transactions.length === 0 ? (
        <div className="card p-8 text-center">
          <Clock className="h-12 w-12 mx-auto mb-4 text-gray-300" />
          <h3 className="text-lg font-medium text-gray-700 mb-2">No Transactions Yet</h3>
          <p className="text-gray-500">
            Start analyzing transactions to see them appear in your history.
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {transactions.map((entry, index) => (
            <div key={index} className="card p-6">
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center space-x-3">
                  {getRiskIcon(entry.result.risk_level)}
                  <div>
                    <h3 className="font-semibold text-gray-800">
                      Transaction #{transactions.length - index}
                    </h3>
                    <p className="text-sm text-gray-500">
                      {formatTimestamp(entry.timestamp)}
                    </p>
                  </div>
                </div>
                <div className={`px-3 py-1 rounded-full text-sm font-medium border ${getRiskColor(entry.result.risk_level)}`}>
                  {entry.result.risk_level}
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
                <div className="bg-gray-50 p-3 rounded-lg">
                  <div className="flex items-center space-x-2 mb-1">
                    <DollarSign className="h-4 w-4 text-gray-600" />
                    <span className="text-sm font-medium text-gray-700">Amount</span>
                  </div>
                  <p className="text-lg font-semibold text-gray-800">
                    ${entry.transaction.Amount?.toFixed(2) || '0.00'}
                  </p>
                </div>

                <div className="bg-gray-50 p-3 rounded-lg">
                  <div className="flex items-center space-x-2 mb-1">
                    <Clock className="h-4 w-4 text-gray-600" />
                    <span className="text-sm font-medium text-gray-700">Time</span>
                  </div>
                  <p className="text-lg font-semibold text-gray-800">
                    {entry.transaction.Time?.toFixed(0) || '0'}s
                  </p>
                </div>

                <div className="bg-gray-50 p-3 rounded-lg">
                  <div className="flex items-center space-x-2 mb-1">
                    <AlertTriangle className="h-4 w-4 text-gray-600" />
                    <span className="text-sm font-medium text-gray-700">Fraud Probability</span>
                  </div>
                  <p className="text-lg font-semibold text-gray-800">
                    {(entry.result.probability * 100).toFixed(1)}%
                  </p>
                </div>
              </div>

              <div className="flex items-center justify-between text-sm">
                <div className="flex items-center space-x-4">
                  <span className="text-gray-600">
                    Prediction: <span className="font-medium">{entry.result.prediction === 1 ? 'Fraud' : 'Legitimate'}</span>
                  </span>
                  <span className="text-gray-600">
                    Confidence: <span className="font-medium">{entry.result.confidence}</span>
                  </span>
                </div>
                <div className="text-gray-500">
                  Dataset: {entry.result.dataset || 'Real Kaggle Dataset'}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Summary Stats */}
      {transactions.length > 0 && (
        <div className="card p-6">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Summary Statistics</h3>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-gray-800">{transactions.length}</div>
              <div className="text-sm text-gray-600">Total Transactions</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-success-600">
                {transactions.filter(t => t.result.risk_level === 'Safe').length}
              </div>
              <div className="text-sm text-gray-600">Safe Transactions</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-warning-600">
                {transactions.filter(t => t.result.risk_level === 'Suspicious').length}
              </div>
              <div className="text-sm text-gray-600">Suspicious</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-danger-600">
                {transactions.filter(t => t.result.risk_level === 'High Risk').length}
              </div>
              <div className="text-sm text-gray-600">High Risk</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default TransactionHistory;

