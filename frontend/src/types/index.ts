export interface TransactionData {
  Time: number;
  V1: number;
  V2: number;
  V3: number;
  V4: number;
  V5: number;
  V6: number;
  V7: number;
  V8: number;
  V9: number;
  V10: number;
  V11: number;
  V12: number;
  V13: number;
  V14: number;
  V15: number;
  V16: number;
  V17: number;
  V18: number;
  V19: number;
  V20: number;
  V21: number;
  V22: number;
  V23: number;
  V24: number;
  V25: number;
  V26: number;
  V27: number;
  V28: number;
  Amount: number;
}

export interface PredictionResponse {
  prediction: number;
  probability: number;
  confidence: string;
  risk_level: string;
}

export interface ModelStats {
  model_performance: {
    accuracy: number;
    precision: number;
    recall: number;
    f1_score: number;
  };
  top_features: Array<{
    feature: string;
    importance: number;
  }>;
  total_features: number;
  training_samples: number;
  test_samples: number;
}

export interface BatchPredictionResult {
  transaction_id: number;
  prediction: number;
  probability: number;
  confidence: string;
  risk_level: string;
}

