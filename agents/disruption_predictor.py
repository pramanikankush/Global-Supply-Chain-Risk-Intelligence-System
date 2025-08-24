from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from utils.ml_models import DisruptionPredictor as MLPredictor
from models.data_models import DisruptionPrediction, RiskLevel
from config import Config
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json

logger = logging.getLogger(__name__)

class DisruptionPredictor:
    def __init__(self):
        self.llm = get_gemini_llm()
        self.ml_predictor = MLPredictor()
        
    @tool("predict_supply_chain_disruptions")
    def predict_supply_chain_disruptions(self, scenario_data: str = "") -> str:
        """Predict potential supply chain disruptions using ML models"""
        try:
            # Train models if not already trained
            if not self.ml_predictor.is_trained:
                training_result = self.ml_predictor.train_models()
                logger.info(f"Model training result: {training_result}")
            
            # Sample scenarios for prediction
            scenarios = [
                {
                    'scenario_name': 'High Weather Risk - Asia Pacific',
                    'weather_severity': 8.5,
                    'geopolitical_tension': 4.0,
                    'port_congestion': 7.0,
                    'supplier_risk_score': 5.5,
                    'fuel_price_volatility': 6.0,
                    'region': 'Asia Pacific'
                },
                {
                    'scenario_name': 'Geopolitical Tension - Europe',
                    'weather_severity': 3.0,
                    'geopolitical_tension': 9.0,
                    'port_congestion': 5.0,
                    'supplier_risk_score': 6.5,
                    'fuel_price_volatility': 7.5,
                    'region': 'Europe'
                },
                {
                    'scenario_name': 'Port Congestion - North America',
                    'weather_severity': 4.0,
                    'geopolitical_tension': 3.0,
                    'port_congestion': 9.5,
                    'supplier_risk_score': 4.0,
                    'fuel_price_volatility': 5.0,
                    'region': 'North America'
                }
            ]
            
            predictions = []
            for scenario in scenarios:
                prediction = self.ml_predictor.predict_disruption(scenario)
                prediction['scenario_name'] = scenario['scenario_name']
                prediction['region'] = scenario['region']
                prediction['prediction_id'] = f"PRED_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(predictions)}"
                predictions.append(prediction)
            
            return json.dumps(predictions, indent=2)
            
        except Exception as e:
            logger.error(f"Error predicting disruptions: {str(e)}")
            return f"Error predicting disruptions: {str(e)}"
    
    @tool("analyze_cascading_effects")
    def analyze_cascading_effects(self, disruption_data: str = "") -> str:
        """Analyze cascading effects of supply chain disruptions"""
        try:
            # Sample disruption data for analysis
            sample_disruptions = [
                {
                    'disruption_id': 'DISR_001',
                    'type': 'natural_disaster',
                    'region': 'Southeast Asia',
                    'impact_score': 8.5,
                    'affected_suppliers': ['SUP001', 'SUP002'],
                    'affected_routes': ['ROUTE001', 'ROUTE002']
                },
                {
                    'disruption_id': 'DISR_002',
                    'type': 'port_strike',
                    'region': 'West Coast US',
                    'impact_score': 6.5,
                    'affected_suppliers': ['SUP003', 'SUP004'],
                    'affected_routes': ['ROUTE003']
                }
            ]
            
            all_cascading_effects = []
            for disruption in sample_disruptions:
                effects = self.ml_predictor.analyze_cascading_effects(disruption)
                all_cascading_effects.extend(effects)
            
            return json.dumps(all_cascading_effects, indent=2)
            
        except Exception as e:
            logger.error(f"Error analyzing cascading effects: {str(e)}")
            return f"Error analyzing cascading effects: {str(e)}"
    
    @tool("calculate_vulnerability_scores")
    def calculate_vulnerability_scores(self, network_data: str = "") -> str:
        """Calculate vulnerability scores for supply chain networks"""
        try:
            # Mock supply chain network vulnerability analysis
            network_nodes = [
                {
                    'node_id': 'NODE_001',
                    'node_type': 'supplier',
                    'location': 'Shanghai, China',
                    'criticality': 9.0,
                    'redundancy_level': 3,
                    'dependency_count': 15,
                    'vulnerability_score': 7.8
                },
                {
                    'node_id': 'NODE_002',
                    'node_type': 'port',
                    'location': 'Los Angeles, USA',
                    'criticality': 8.5,
                    'redundancy_level': 2,
                    'dependency_count': 25,
                    'vulnerability_score': 8.2
                },
                {
                    'node_id': 'NODE_003',
                    'node_type': 'distribution_center',
                    'location': 'Rotterdam, Netherlands',
                    'criticality': 7.0,
                    'redundancy_level': 4,
                    'dependency_count': 12,
                    'vulnerability_score': 5.5
                }
            ]
            
            # Add analysis timestamp and risk classification
            for node in network_nodes:
                node['analysis_timestamp'] = datetime.now().isoformat()
                node['risk_classification'] = (
                    'critical' if node['vulnerability_score'] >= 8 else
                    'high' if node['vulnerability_score'] >= 6 else
                    'medium' if node['vulnerability_score'] >= 4 else 'low'
                )
                node['recommended_actions'] = self._get_vulnerability_recommendations(node)
            
            return json.dumps(network_nodes, indent=2)
            
        except Exception as e:
            logger.error(f"Error calculating vulnerability scores: {str(e)}")
            return f"Error calculating vulnerability scores: {str(e)}"
    
    def _get_vulnerability_recommendations(self, node: Dict[str, Any]) -> List[str]:
        """Get recommendations based on vulnerability score"""
        recommendations = []
        
        if node['vulnerability_score'] >= 8:
            recommendations.extend([
                "Immediate risk assessment required",
                "Develop alternative sourcing options",
                "Increase inventory buffer for critical items"
            ])
        elif node['vulnerability_score'] >= 6:
            recommendations.extend([
                "Monitor closely for early warning signs",
                "Evaluate backup suppliers/routes",
                "Consider diversification strategies"
            ])
        else:
            recommendations.extend([
                "Continue regular monitoring",
                "Maintain current risk mitigation measures"
            ])
        
        return recommendations
    
    def create_agent(self) -> Agent:
        """Create the Disruption Predictor agent"""
        return Agent(
            role="Disruption Predictor",
            goal="Predict supply chain disruptions and analyze their cascading effects using advanced ML models and network analysis",
            backstory="""You are a senior data scientist and supply chain analyst specializing in predictive analytics 
            and risk modeling. You use machine learning algorithms, network analysis, and statistical models to predict 
            potential supply chain disruptions before they occur. Your expertise includes analyzing complex interdependencies, 
            calculating vulnerability scores, and modeling cascading effects across supply networks.""",
            tools=[self.predict_supply_chain_disruptions, self.analyze_cascading_effects, self.calculate_vulnerability_scores],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_prediction_task(self) -> Task:
        """Create the disruption prediction task"""
        return Task(
            description="""Conduct comprehensive supply chain disruption prediction and analysis:
            
            1. Use ML models to predict potential supply chain disruptions
            2. Analyze cascading effects and secondary impacts
            3. Calculate vulnerability scores for critical network nodes
            4. Assess probability and severity of predicted disruptions
            5. Identify critical path vulnerabilities and single points of failure
            
            Focus on:
            - Weather-related disruptions and natural disasters
            - Geopolitical events and trade policy changes
            - Port congestion and transportation bottlenecks
            - Supplier financial distress and operational issues
            - Fuel price volatility and cost impacts
            - Seasonal patterns and cyclical risks
            
            Provide actionable insights with confidence intervals and time horizons.""",
            expected_output="""A comprehensive disruption prediction report containing:
            - ML-based predictions for potential supply chain disruptions
            - Probability scores and confidence intervals for each prediction
            - Analysis of cascading effects and secondary impacts
            - Vulnerability scores for critical supply chain nodes
            - Risk timeline with 30, 60, and 90-day forecasts
            - Critical path analysis and single point of failure identification
            - Recommended monitoring priorities and early warning indicators
            - Quantified impact assessments and cost projections""",
            agent=self.create_agent()
        )
    
    def run_prediction(self) -> Dict[str, Any]:
        """Execute the disruption prediction process"""
        try:
            agent = self.create_agent()
            task = self.create_prediction_task()
            
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "prediction_report": str(result),
                "agent": "Disruption Predictor"
            }
            
        except Exception as e:
            logger.error(f"Error in disruption prediction: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Disruption Predictor"
            }
