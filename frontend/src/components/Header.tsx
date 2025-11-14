import React from 'react';
import { Shield, Activity, BarChart3 } from 'lucide-react';

const Header: React.FC = () => {
  return (
    <header className="bg-gradient-to-r from-primary-600 to-primary-800 text-white shadow-lg">
      <div className="container mx-auto px-4 py-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Shield className="h-8 w-8" />
            <div>
              <h1 className="text-2xl font-bold">FraudGuard</h1>
              <p className="text-primary-100 text-sm">AI-Powered Credit Card Fraud Detection</p>
            </div>
          </div>
          
          <div className="flex items-center space-x-6">
            <div className="flex items-center space-x-2 text-primary-100">
              <Activity className="h-5 w-5" />
              <span className="text-sm">Real-time Detection</span>
            </div>
            <div className="flex items-center space-x-2 text-primary-100">
              <BarChart3 className="h-5 w-5" />
              <span className="text-sm">Advanced Analytics</span>
            </div>
            {/* Download button removed */}
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;

