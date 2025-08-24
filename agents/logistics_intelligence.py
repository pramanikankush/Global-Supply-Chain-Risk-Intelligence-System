from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from models.data_models import ShippingRoute, RiskLevel
from config import Config
import logging
from datetime import datetime
from typing import List, Dict, Any
import json
import requests

logger = logging.getLogger(__name__)

class LogisticsIntelligenceProcessor:
    def __init__(self):
        self.llm = get_gemini_llm()
        
    @tool("analyze_shipping_routes")
    def analyze_shipping_routes(self, route_data: str = "") -> str:
        """Analyze shipping routes and transportation networks"""
        try:
            # Mock shipping route data - in real implementation, would connect to maritime APIs
            shipping_routes = [
                {
                    'route_id': 'ASIA-US-001',
                    'origin': 'Shanghai, China',
                    'destination': 'Los Angeles, USA',
                    'route_type': 'sea',
                    'distance_km': 11500,
                    'avg_transit_time_days': 14,
                    'current_congestion': 'high',
                    'fuel_cost_per_km': 0.85,
                    'reliability_score': 7.2,
                    'vessel_capacity_utilization': 92,
                    'weather_risk': 'medium',
                    'alternative_routes': ['ASIA-US-002', 'ASIA-US-003']
                },
                {
                    'route_id': 'EU-ASIA-001',
                    'origin': 'Rotterdam, Netherlands',
                    'destination': 'Singapore',
                    'route_type': 'sea',
                    'distance_km': 16800,
                    'avg_transit_time_days': 21,
                    'current_congestion': 'medium',
                    'fuel_cost_per_km': 0.78,
                    'reliability_score': 8.5,
                    'vessel_capacity_utilization': 78,
                    'weather_risk': 'low',
                    'alternative_routes': ['EU-ASIA-002']
                },
                {
                    'route_id': 'US-MEX-001',
                    'origin': 'Los Angeles, USA',
                    'destination': 'Mexico City, Mexico',
                    'route_type': 'land',
                    'distance_km': 2500,
                    'avg_transit_time_days': 3,
                    'current_congestion': 'low',
                    'fuel_cost_per_km': 1.20,
                    'reliability_score': 9.1,
                    'vessel_capacity_utilization': 65,
                    'weather_risk': 'low',
                    'alternative_routes': ['US-MEX-002']
                }
            ]
            
            # Add timestamp to each route
            for route in shipping_routes:
                route['timestamp'] = datetime.now().isoformat()
                route['analysis_date'] = datetime.now().strftime('%Y-%m-%d')
            
            return json.dumps(shipping_routes, indent=2)
            
        except Exception as e:
            logger.error(f"Error analyzing shipping routes: {str(e)}")
            return f"Error analyzing shipping routes: {str(e)}"
    
    @tool("monitor_port_congestion")
    def monitor_port_congestion(self, ports: str = "Shanghai,Los Angeles,Rotterdam,Singapore,Hamburg") -> str:
        """Monitor port congestion and delays"""
        try:
            port_list = ports.split(',')
            congestion_data = []
            
            # Mock port congestion data
            port_status = {
                'Shanghai': {'congestion_level': 'high', 'avg_wait_hours': 48, 'vessel_count': 156, 'efficiency': 72},
                'Los Angeles': {'congestion_level': 'critical', 'avg_wait_hours': 72, 'vessel_count': 89, 'efficiency': 58},
                'Rotterdam': {'congestion_level': 'medium', 'avg_wait_hours': 24, 'vessel_count': 67, 'efficiency': 85},
                'Singapore': {'congestion_level': 'low', 'avg_wait_hours': 12, 'vessel_count': 134, 'efficiency': 92},
                'Hamburg': {'congestion_level': 'medium', 'avg_wait_hours': 30, 'vessel_count': 45, 'efficiency': 78}
            }
            
            for port in port_list:
                port_clean = port.strip()
                if port_clean in port_status:
                    status = port_status[port_clean]
                    congestion_data.append({
                        'port_name': port_clean,
                        'congestion_level': status['congestion_level'],
                        'avg_wait_time_hours': status['avg_wait_hours'],
                        'vessels_waiting': status['vessel_count'],
                        'operational_efficiency': status['efficiency'],
                        'capacity_utilization': min(100, status['vessel_count'] * 0.8),
                        'estimated_clearance_days': status['avg_wait_hours'] / 24,
                        'timestamp': datetime.now().isoformat()
                    })
            
            return json.dumps(congestion_data, indent=2)
            
        except Exception as e:
            logger.error(f"Error monitoring port congestion: {str(e)}")
            return f"Error monitoring port congestion: {str(e)}"
    
    @tool("track_fuel_costs")
    def track_fuel_costs(self, fuel_types: str = "marine_fuel,diesel,jet_fuel") -> str:
        """Track fuel prices and transportation costs"""
        try:
            fuel_list = fuel_types.split(',')
            fuel_data = []
            
            # Mock fuel price data - in real implementation, would connect to commodity APIs
            fuel_prices = {
                'marine_fuel': {'price_per_ton': 650, 'change_percent': 2.5, 'volatility': 'medium'},
                'diesel': {'price_per_liter': 1.45, 'change_percent': 1.8, 'volatility': 'low'},
                'jet_fuel': {'price_per_liter': 0.85, 'change_percent': -0.5, 'volatility': 'high'}
            }
            
            for fuel_type in fuel_list:
                fuel_clean = fuel_type.strip()
                if fuel_clean in fuel_prices:
                    price_info = fuel_prices[fuel_clean]
                    fuel_data.append({
                        'fuel_type': fuel_clean,
                        'current_price': price_info['price_per_ton'] if 'ton' in str(price_info) else price_info['price_per_liter'],
                        'unit': 'per_ton' if fuel_clean == 'marine_fuel' else 'per_liter',
                        'change_percent_24h': price_info['change_percent'],
                        'volatility_level': price_info['volatility'],
                        'price_trend': 'increasing' if price_info['change_percent'] > 0 else 'decreasing',
                        'impact_on_shipping': 'high' if abs(price_info['change_percent']) > 2 else 'medium',
                        'timestamp': datetime.now().isoformat()
                    })
            
            return json.dumps(fuel_data, indent=2)
            
        except Exception as e:
            logger.error(f"Error tracking fuel costs: {str(e)}")
            return f"Error tracking fuel costs: {str(e)}"
    
    def create_agent(self) -> Agent:
        """Create the Logistics Intelligence Processor agent"""
        return Agent(
            role="Logistics Intelligence Processor",
            goal="Analyze shipping routes, monitor port congestion, and track transportation costs to optimize logistics operations",
            backstory="""You are a logistics intelligence expert with deep knowledge of global shipping networks, 
            port operations, and transportation economics. You specialize in analyzing shipping route efficiency, 
            monitoring port congestion patterns, and tracking fuel costs that impact transportation decisions. 
            Your insights help optimize logistics operations and identify alternative routing options.""",
            tools=[self.analyze_shipping_routes, self.monitor_port_congestion, self.track_fuel_costs],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_analysis_task(self) -> Task:
        """Create the logistics intelligence analysis task"""
        return Task(
            description="""Conduct comprehensive logistics intelligence analysis:
            
            1. Analyze current shipping routes and transportation networks
            2. Monitor port congestion levels and operational efficiency
            3. Track fuel costs and their impact on transportation expenses
            4. Evaluate route reliability and transit time performance
            5. Identify bottlenecks and optimization opportunities
            
            Focus on:
            - Route efficiency and reliability metrics
            - Port congestion levels and wait times
            - Fuel cost trends and transportation economics
            - Alternative routing options and backup plans
            - Capacity utilization and operational constraints
            - Weather and seasonal impact on logistics
            
            Provide actionable insights for logistics optimization.""",
            expected_output="""A comprehensive logistics intelligence report containing:
            - Analysis of key shipping routes with efficiency metrics
            - Port congestion status and operational performance
            - Fuel cost trends and transportation cost analysis
            - Route reliability scores and performance indicators
            - Identification of logistics bottlenecks and constraints
            - Alternative routing recommendations
            - Cost optimization opportunities and savings potential
            - Risk assessment for current logistics operations""",
            agent=self.create_agent()
        )
    
    def run_analysis(self) -> Dict[str, Any]:
        """Execute the logistics intelligence analysis process"""
        try:
            agent = self.create_agent()
            task = self.create_analysis_task()
            
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "analysis_report": str(result),
                "agent": "Logistics Intelligence Processor"
            }
            
        except Exception as e:
            logger.error(f"Error in logistics intelligence analysis: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Logistics Intelligence Processor"
            }
