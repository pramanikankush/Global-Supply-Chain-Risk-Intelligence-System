import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, mean_squared_error
import joblib
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import json

logger = logging.getLogger(__name__)

class DisruptionPredictor:
    def __init__(self):
        self.risk_classifier = RandomForestClassifier(n_estimators=100, random_state=42)
        self.impact_regressor = GradientBoostingRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        
    def generate_training_data(self, n_samples: int = 1000) -> Tuple[pd.DataFrame, np.ndarray, np.ndarray]:
        """Generate synthetic training data for disruption prediction"""
        np.random.seed(42)
        
        # Generate features
        data = {
            'weather_severity': np.random.uniform(0, 10, n_samples),
            'geopolitical_tension': np.random.uniform(0, 10, n_samples),
            'port_congestion': np.random.uniform(0, 10, n_samples),
            'supplier_risk_score': np.random.uniform(0, 10, n_samples),
            'fuel_price_volatility': np.random.uniform(0, 10, n_samples),
            'seasonal_factor': np.random.uniform(0, 5, n_samples),
            'economic_indicator': np.random.uniform(-5, 5, n_samples),
            'trade_volume': np.random.uniform(0, 100, n_samples),
            'route_reliability': np.random.uniform(5, 10, n_samples),
            'historical_disruptions': np.random.poisson(2, n_samples)
        }
        
        df = pd.DataFrame(data)
        
        # Generate target variables based on features
        risk_score = (
            df['weather_severity'] * 0.2 +
            df['geopolitical_tension'] * 0.25 +
            df['port_congestion'] * 0.15 +
            df['supplier_risk_score'] * 0.2 +
            df['fuel_price_volatility'] * 0.1 +
            df['historical_disruptions'] * 0.1
        )
        
        # Classify risk levels
        risk_labels = np.where(risk_score < 3, 'low',
                              np.where(risk_score < 6, 'medium',
                                      np.where(risk_score < 8, 'high', 'critical')))
        
        # Generate impact scores (0-10)
        impact_scores = np.clip(risk_score + np.random.normal(0, 1, n_samples), 0, 10)
        
        return df, risk_labels, impact_scores
    
    def train_models(self) -> Dict[str, Any]:
        """Train the disruption prediction models"""
        try:
            # Generate training data
            X, risk_labels, impact_scores = self.generate_training_data()
            
            # Prepare data for classification
            X_scaled = self.scaler.fit_transform(X)
            risk_encoded = self.label_encoder.fit_transform(risk_labels)
            
            # Split data
            X_train, X_test, y_risk_train, y_risk_test, y_impact_train, y_impact_test = train_test_split(
                X_scaled, risk_encoded, impact_scores, test_size=0.2, random_state=42
            )
            
            # Train risk classifier
            self.risk_classifier.fit(X_train, y_risk_train)
            risk_predictions = self.risk_classifier.predict(X_test)
            risk_accuracy = accuracy_score(y_risk_test, risk_predictions)
            
            # Train impact regressor
            self.impact_regressor.fit(X_train, y_impact_train)
            impact_predictions = self.impact_regressor.predict(X_test)
            impact_mse = mean_squared_error(y_impact_test, impact_predictions)
            
            self.is_trained = True
            
            return {
                'status': 'success',
                'risk_accuracy': risk_accuracy,
                'impact_mse': impact_mse,
                'training_samples': len(X),
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error training models: {str(e)}")
            return {
                'status': 'error',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def predict_disruption(self, features: Dict[str, float]) -> Dict[str, Any]:
        """Predict disruption risk and impact"""
        try:
            if not self.is_trained:
                self.train_models()
            
            # Prepare input data
            feature_array = np.array([[
                features.get('weather_severity', 5),
                features.get('geopolitical_tension', 5),
                features.get('port_congestion', 5),
                features.get('supplier_risk_score', 5),
                features.get('fuel_price_volatility', 5),
                features.get('seasonal_factor', 2.5),
                features.get('economic_indicator', 0),
                features.get('trade_volume', 50),
                features.get('route_reliability', 7.5),
                features.get('historical_disruptions', 2)
            ]])
            
            # Scale features
            feature_scaled = self.scaler.transform(feature_array)
            
            # Make predictions
            risk_prediction = self.risk_classifier.predict(feature_scaled)[0]
            risk_probability = self.risk_classifier.predict_proba(feature_scaled)[0]
            impact_prediction = self.impact_regressor.predict(feature_scaled)[0]
            
            # Convert risk prediction back to label
            risk_label = self.label_encoder.inverse_transform([risk_prediction])[0]
            
            return {
                'risk_level': risk_label,
                'risk_probabilities': {
                    label: float(prob) for label, prob in 
                    zip(self.label_encoder.classes_, risk_probability)
                },
                'impact_score': float(impact_prediction),
                'confidence_score': float(np.max(risk_probability)),
                'prediction_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error making prediction: {str(e)}")
            return {
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def analyze_cascading_effects(self, disruption_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze potential cascading effects of a disruption"""
        try:
            cascading_effects = []
            
            # Mock cascading effect analysis
            primary_impact = disruption_data.get('impact_score', 5)
            affected_region = disruption_data.get('region', 'Unknown')
            
            # Simulate cascading effects
            effects = [
                {
                    'effect_type': 'supplier_shortage',
                    'probability': min(0.9, primary_impact / 10),
                    'estimated_delay_days': int(primary_impact * 2),
                    'affected_suppliers': ['SUP001', 'SUP002', 'SUP003'],
                    'mitigation_cost': primary_impact * 50000
                },
                {
                    'effect_type': 'route_congestion',
                    'probability': min(0.8, primary_impact / 12),
                    'estimated_delay_days': int(primary_impact * 1.5),
                    'affected_routes': ['ROUTE001', 'ROUTE002'],
                    'mitigation_cost': primary_impact * 30000
                },
                {
                    'effect_type': 'inventory_shortage',
                    'probability': min(0.7, primary_impact / 15),
                    'estimated_delay_days': int(primary_impact * 3),
                    'affected_products': ['PROD001', 'PROD002'],
                    'mitigation_cost': primary_impact * 75000
                }
            ]
            
            for effect in effects:
                effect['region'] = affected_region
                effect['analysis_timestamp'] = datetime.now().isoformat()
                cascading_effects.append(effect)
            
            return cascading_effects
            
        except Exception as e:
            logger.error(f"Error analyzing cascading effects: {str(e)}")
            return []
    
    def save_models(self, filepath: str) -> bool:
        """Save trained models to disk"""
        try:
            model_data = {
                'risk_classifier': self.risk_classifier,
                'impact_regressor': self.impact_regressor,
                'scaler': self.scaler,
                'label_encoder': self.label_encoder,
                'is_trained': self.is_trained
            }
            joblib.dump(model_data, filepath)
            return True
        except Exception as e:
            logger.error(f"Error saving models: {str(e)}")
            return False
    
    def load_models(self, filepath: str) -> bool:
        """Load trained models from disk"""
        try:
            model_data = joblib.load(filepath)
            self.risk_classifier = model_data['risk_classifier']
            self.impact_regressor = model_data['impact_regressor']
            self.scaler = model_data['scaler']
            self.label_encoder = model_data['label_encoder']
            self.is_trained = model_data['is_trained']
            return True
        except Exception as e:
            logger.error(f"Error loading models: {str(e)}")
            return False
