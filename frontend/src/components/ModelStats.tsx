import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { TrendingUp, Target, Zap, Database, Brain } from 'lucide-react';
import { ModelStats as ModelStatsType } from '../types';
import { fraudDetectionAPI } from '../services/api';

const ModelStats: React.FC = () => {
  const [stats, setStats] = useState<ModelStatsType | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      setLoading(true);
      const data = await fraudDetectionAPI.getModelStats();
      setStats(data);
    } catch (err) {
      setError('Failed to load model statistics');
      console.error('Error fetching stats:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="card p-6">
        <div className="flex items-center justify-center space-x-3">
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-600"></div>
          <span className="text-lg font-medium text-gray-700">Loading model statistics...</span>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="card p-6">
        <div className="text-center text-danger-600">
          <p className="text-lg font-medium">{error}</p>
          <button
            onClick={fetchStats}
            className="btn-primary mt-4"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (!stats) return null;

  const performanceData = [
    { metric: 'Accuracy', value: stats.model_performance.accuracy * 100, color: '#10b981' },
    { metric: 'Precision', value: stats.model_performance.precision * 100, color: '#3b82f6' },
    { metric: 'Recall', value: stats.model_performance.recall * 100, color: '#f59e0b' },
    { metric: 'F1-Score', value: stats.model_performance.f1_score * 100, color: '#ef4444' },
  ];

  const pieData = [
    { name: 'Training', value: stats.training_samples, color: '#3b82f6' },
    { name: 'Testing', value: stats.test_samples, color: '#10b981' },
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="card p-6">
        <div className="flex items-center space-x-2 mb-4">
          <Brain className="h-6 w-6 text-primary-600" />
          <h2 className="text-xl font-semibold text-gray-800">Model Performance</h2>
        </div>
        <p className="text-gray-600">
          Real-time performance metrics and feature importance analysis for the fraud detection model.
        </p>
      </div>

      {/* Performance Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="card p-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-success-100 rounded-lg">
              <Target className="h-6 w-6 text-success-600" />
            </div>
            <div>
              <p className="text-sm text-gray-600">Accuracy</p>
              <p className="text-2xl font-bold text-success-600">
                {(stats.model_performance.accuracy * 100).toFixed(1)}%
              </p>
            </div>
          </div>
        </div>

        <div className="card p-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-primary-100 rounded-lg">
              <TrendingUp className="h-6 w-6 text-primary-600" />
            </div>
            <div>
              <p className="text-sm text-gray-600">Precision</p>
              <p className="text-2xl font-bold text-primary-600">
                {(stats.model_performance.precision * 100).toFixed(1)}%
              </p>
            </div>
          </div>
        </div>

        <div className="card p-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-warning-100 rounded-lg">
              <Zap className="h-6 w-6 text-warning-600" />
            </div>
            <div>
              <p className="text-sm text-gray-600">Recall</p>
              <p className="text-2xl font-bold text-warning-600">
                {(stats.model_performance.recall * 100).toFixed(1)}%
              </p>
            </div>
          </div>
        </div>

        <div className="card p-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-danger-100 rounded-lg">
              <Database className="h-6 w-6 text-danger-600" />
            </div>
            <div>
              <p className="text-sm text-gray-600">F1-Score</p>
              <p className="text-2xl font-bold text-danger-600">
                {(stats.model_performance.f1_score * 100).toFixed(1)}%
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Performance Chart */}
        <div className="card p-6">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Performance Metrics</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={performanceData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="metric" />
              <YAxis />
              <Tooltip formatter={(value) => [`${value}%`, 'Score']} />
              <Bar dataKey="value" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Data Distribution */}
        <div className="card p-6">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Data Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={pieData}
                cx="50%"
                cy="50%"
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
              >
                {pieData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Feature Importance */}
      <div className="card p-6">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Top 10 Most Important Features</h3>
        <div className="space-y-3">
          {stats.top_features.map((feature, index) => (
            <div key={feature.feature} className="flex items-center space-x-4">
              <div className="w-8 h-8 bg-primary-100 text-primary-600 rounded-full flex items-center justify-center text-sm font-medium">
                {index + 1}
              </div>
              <div className="flex-1">
                <div className="flex justify-between items-center mb-1">
                  <span className="font-medium text-gray-700">{feature.feature}</span>
                  <span className="text-sm text-gray-600">{(feature.importance * 100).toFixed(2)}%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-primary-600 h-2 rounded-full transition-all duration-500"
                    style={{ width: `${feature.importance * 100}%` }}
                  ></div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Model Info */}
      <div className="card p-6">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Model Information</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <Database className="h-8 w-8 text-primary-600 mx-auto mb-2" />
            <p className="text-2xl font-bold text-gray-800">{stats.total_features}</p>
            <p className="text-sm text-gray-600">Total Features</p>
          </div>
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <TrendingUp className="h-8 w-8 text-success-600 mx-auto mb-2" />
            <p className="text-2xl font-bold text-gray-800">{stats.training_samples.toLocaleString()}</p>
            <p className="text-sm text-gray-600">Training Samples</p>
          </div>
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <Target className="h-8 w-8 text-warning-600 mx-auto mb-2" />
            <p className="text-2xl font-bold text-gray-800">{stats.test_samples.toLocaleString()}</p>
            <p className="text-sm text-gray-600">Test Samples</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ModelStats;

