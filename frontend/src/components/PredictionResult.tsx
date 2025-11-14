import React from 'react';
import { CheckCircle, AlertTriangle, XCircle, TrendingUp, Shield, Clock } from 'lucide-react';
import { PredictionResponse } from '../types';

interface PredictionResultProps {
  result: PredictionResponse | null;
  isLoading: boolean;
}

const PredictionResult: React.FC<PredictionResultProps> = ({ result, isLoading }) => {
  if (isLoading) {
    return (
      <div className="card p-6">
        <div className="flex items-center justify-center space-x-3">
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-600"></div>
          <span className="text-lg font-medium text-gray-700">Analyzing transaction...</span>
        </div>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="card p-6">
        <div className="text-center text-gray-500">
          <Shield className="h-12 w-12 mx-auto mb-4 text-gray-300" />
          <p className="text-lg">Submit a transaction to see fraud analysis</p>
        </div>
      </div>
    );
  }

  const getRiskIcon = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Safe':
        return <CheckCircle className="h-6 w-6 text-success-600" />;
      case 'Suspicious':
        return <AlertTriangle className="h-6 w-6 text-warning-600" />;
      case 'High Risk':
        return <XCircle className="h-6 w-6 text-danger-600" />;
      default:
        return <Shield className="h-6 w-6 text-gray-600" />;
    }
  };

  const getRiskColor = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Safe':
        return 'status-safe';
      case 'Suspicious':
        return 'status-suspicious';
      case 'High Risk':
        return 'status-danger';
      default:
        return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const getConfidenceColor = (confidence: string) => {
    switch (confidence) {
      case 'High':
        return 'text-danger-600';
      case 'Medium':
        return 'text-warning-600';
      case 'Low':
        return 'text-success-600';
      default:
        return 'text-gray-600';
    }
  };

  return (
    <div className="card p-6">
      <div className="flex items-center space-x-2 mb-6">
        <Shield className="h-6 w-6 text-primary-600" />
        <h2 className="text-xl font-semibold text-gray-800">Fraud Analysis Result</h2>
      </div>

      <div className="space-y-6">
        {/* Main Result */}
        <div className={`p-4 rounded-lg border-2 ${getRiskColor(result.risk_level)}`}>
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center space-x-3">
              {getRiskIcon(result.risk_level)}
              <div>
                <h3 className="text-lg font-semibold">Risk Level: {result.risk_level}</h3>
                <p className="text-sm opacity-75">
                  {result.prediction === 1 ? 'Fraudulent Transaction Detected' : 'Legitimate Transaction'}
                </p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-2xl font-bold">
                {(() => {
                  const pct = result.probability * 100;
                  if (pct === 0) return '0%';
                  if (pct < 1) return '1.0%';
                  return `${pct.toFixed(1)}%`;
                })()}
              </div>
              <div className="text-sm opacity-75">Fraud Probability</div>
            </div>
          </div>
        </div>

        {/* Detailed Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-gray-50 p-4 rounded-lg">
            <div className="flex items-center space-x-2 mb-2">
              <TrendingUp className="h-5 w-5 text-primary-600" />
              <span className="font-medium text-gray-700">Confidence Level</span>
            </div>
            <div className={`text-2xl font-bold ${getConfidenceColor(result.confidence)}`}>
              {result.confidence}
            </div>
            <div className="text-sm text-gray-600">
              Model confidence in this prediction
            </div>
          </div>

          <div className="bg-gray-50 p-4 rounded-lg">
            <div className="flex items-center space-x-2 mb-2">
              <Clock className="h-5 w-5 text-primary-600" />
              <span className="font-medium text-gray-700">Prediction</span>
            </div>
            <div className={`text-2xl font-bold ${result.prediction === 1 ? 'text-danger-600' : 'text-success-600'}`}>
              {result.prediction === 1 ? 'FRAUD' : 'LEGITIMATE'}
            </div>
            <div className="text-sm text-gray-600">
              Binary classification result
            </div>
          </div>
        </div>

        {/* Probability Bar */}
        <div className="space-y-2">
          <div className="flex justify-between text-sm text-gray-600">
            <span>Fraud Probability</span>
            <span>{(result.probability * 100).toFixed(1)}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-3">
            <div
              className={`h-3 rounded-full transition-all duration-500 ${
                result.probability < 0.3
                  ? 'bg-success-500'
                  : result.probability < 0.7
                  ? 'bg-warning-500'
                  : 'bg-danger-500'
              }`}
              style={{ width: `${result.probability * 100}%` }}
            ></div>
          </div>
          <div className="flex justify-between text-xs text-gray-500">
            <span>0%</span>
            <span>50%</span>
            <span>100%</span>
          </div>
        </div>

        {/* Recommendations */}
        <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
          <h4 className="font-medium text-blue-800 mb-2">Recommendations</h4>
          <ul className="text-sm text-blue-700 space-y-1">
            {result.risk_level === 'High Risk' && (
              <li>• Block this transaction immediately</li>
            )}
            {result.risk_level === 'Suspicious' && (
              <li>• Request additional verification from the customer</li>
            )}
            {result.risk_level === 'Safe' && (
              <li>• Transaction appears legitimate, proceed normally</li>
            )}
            <li>• Monitor similar transactions for patterns</li>
            <li>• Update fraud detection model with new data</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default PredictionResult;

