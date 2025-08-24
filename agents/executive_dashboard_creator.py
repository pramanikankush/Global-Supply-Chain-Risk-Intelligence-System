from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from models.data_models import DashboardMetrics, SupplyChainAlert, RiskLevel
from config import Config
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

logger = logging.getLogger(__name__)

class ExecutiveDashboardCreator:
    def __init__(self):
        self.llm = get_gemini_llm()
        
    @tool("generate_risk_dashboard")
    def generate_risk_dashboard(self, metrics_data: str = "") -> str:
        """Generate real-time supply chain risk dashboard data"""
        try:
            # Mock dashboard metrics - in real implementation, would aggregate from all agents
            dashboard_data = {
                'overview_metrics': {
                    'total_suppliers': 156,
                    'active_routes': 34,
                    'current_alerts': 8,
                    'avg_risk_score': 6.2,
                    'supply_chain_health_score': 78.5,
                    'cost_optimization_potential': 12.3,
                    'last_updated': datetime.now().isoformat()
                },
                'regional_risk_breakdown': {
                    'Asia Pacific': 7.2,
                    'North America': 4.8,
                    'Europe': 5.1,
                    'Latin America': 6.9,
                    'Middle East': 8.1,
                    'Africa': 7.8
                },
                'risk_categories': {
                    'supplier_risk': 6.5,
                    'logistics_risk': 5.8,
                    'geopolitical_risk': 7.2,
                    'weather_risk': 4.9,
                    'economic_risk': 6.1,
                    'cyber_risk': 5.5
                },
                'top_risks': [
                    'Port congestion in Los Angeles',
                    'Geopolitical tensions in Eastern Europe',
                    'Supplier financial distress in Southeast Asia',
                    'Weather disruptions in shipping lanes',
                    'Fuel price volatility'
                ],
                'trend_data': {
                    'risk_score_trend': [6.8, 6.5, 6.7, 6.2, 6.0, 6.2],
                    'alert_count_trend': [12, 10, 15, 8, 6, 8],
                    'dates': ['2024-01-01', '2024-01-08', '2024-01-15', '2024-01-22', '2024-01-29', '2024-02-05']
                }
            }
            
            return json.dumps(dashboard_data, indent=2)
            
        except Exception as e:
            logger.error(f"Error generating risk dashboard: {str(e)}")
            return f"Error generating risk dashboard: {str(e)}"
    
    @tool("create_impact_reports")
    def create_impact_reports(self, disruption_data: str = "") -> str:
        """Create detailed disruption impact reports"""
        try:
            impact_reports = [
                {
                    'report_id': 'RPT_001',
                    'report_type': 'disruption_impact',
                    'title': 'Port Congestion Impact Analysis - Los Angeles',
                    'executive_summary': 'Severe congestion at Los Angeles port causing 48-hour delays affecting 23 suppliers and $2.3M in potential revenue impact.',
                    'key_findings': [
                        'Average vessel wait time increased to 72 hours',
                        '23 suppliers affected with delivery delays',
                        'Estimated revenue impact: $2.3M over next 30 days',
                        'Alternative routing through Oakland adds 15% to shipping costs'
                    ],
                    'affected_entities': {
                        'suppliers': ['SUP001', 'SUP007', 'SUP012', 'SUP018'],
                        'routes': ['ASIA-US-001', 'ASIA-US-003'],
                        'products': ['Electronics', 'Automotive Parts', 'Textiles'],
                        'customers': ['Customer_A', 'Customer_B', 'Customer_C']
                    },
                    'financial_impact': {
                        'direct_costs': 850000,
                        'opportunity_costs': 1450000,
                        'mitigation_costs': 320000,
                        'total_impact': 2620000
                    },
                    'timeline': {
                        'disruption_start': '2024-02-01',
                        'peak_impact': '2024-02-05',
                        'estimated_resolution': '2024-02-15'
                    },
                    'recommendations': [
                        'Immediately redirect 40% of shipments to Oakland port',
                        'Activate air freight for critical components',
                        'Communicate delays to affected customers',
                        'Implement dynamic routing for future shipments'
                    ],
                    'created_at': datetime.now().isoformat()
                },
                {
                    'report_id': 'RPT_002',
                    'report_type': 'supplier_risk',
                    'title': 'Supplier Financial Distress Alert - Southeast Asia',
                    'executive_summary': 'Three key suppliers in Southeast Asia showing financial distress indicators requiring immediate risk assessment.',
                    'key_findings': [
                        'Debt-to-equity ratios exceeding industry benchmarks',
                        'Delayed payments to sub-suppliers reported',
                        'Credit rating downgrades in past 30 days',
                        'Production capacity utilization below 60%'
                    ],
                    'affected_entities': {
                        'suppliers': ['SUP025', 'SUP031', 'SUP044'],
                        'routes': ['ASIA-EU-001', 'ASIA-US-002'],
                        'products': ['Semiconductors', 'Electronic Components'],
                        'revenue_at_risk': 4200000
                    },
                    'financial_impact': {
                        'direct_costs': 0,
                        'opportunity_costs': 4200000,
                        'mitigation_costs': 680000,
                        'total_impact': 4880000
                    },
                    'timeline': {
                        'risk_identified': '2024-02-03',
                        'assessment_deadline': '2024-02-10',
                        'decision_required': '2024-02-15'
                    },
                    'recommendations': [
                        'Conduct immediate financial health assessments',
                        'Identify and qualify backup suppliers',
                        'Negotiate payment terms and support measures',
                        'Develop transition plans for critical components'
                    ],
                    'created_at': datetime.now().isoformat()
                }
            ]
            
            return json.dumps(impact_reports, indent=2)
            
        except Exception as e:
            logger.error(f"Error creating impact reports: {str(e)}")
            return f"Error creating impact reports: {str(e)}"
    
    @tool("generate_strategic_recommendations")
    def generate_strategic_recommendations(self, analysis_data: str = "") -> str:
        """Generate strategic planning recommendations"""
        try:
            strategic_recommendations = [
                {
                    'recommendation_id': 'STRAT_001',
                    'category': 'risk_reduction',
                    'priority': 'high',
                    'title': 'Implement Multi-Region Supplier Strategy',
                    'description': 'Reduce geographical concentration risk by establishing suppliers in at least 3 different regions for critical components.',
                    'business_case': {
                        'problem_statement': 'Current supplier base concentrated in Asia Pacific (68%) creates significant regional risk exposure.',
                        'proposed_solution': 'Diversify supplier base across Americas (25%), Europe (25%), and Asia Pacific (50%).',
                        'expected_benefits': [
                            'Reduce regional risk exposure by 40%',
                            'Improve supply chain resilience',
                            'Reduce average disruption impact by 35%'
                        ],
                        'investment_required': 1200000,
                        'payback_period_months': 18,
                        'roi_percentage': 245
                    },
                    'implementation_plan': {
                        'phase_1': 'Supplier identification and qualification (Weeks 1-8)',
                        'phase_2': 'Contract negotiation and pilot programs (Weeks 9-16)',
                        'phase_3': 'Volume transition and optimization (Weeks 17-24)',
                        'total_duration_weeks': 24
                    },
                    'success_metrics': [
                        'Regional supplier distribution ratio',
                        'Supply chain risk score reduction',
                        'Disruption recovery time improvement'
                    ],
                    'created_at': datetime.now().isoformat()
                },
                {
                    'recommendation_id': 'STRAT_002',
                    'category': 'technology_enhancement',
                    'priority': 'medium',
                    'title': 'Deploy AI-Powered Predictive Analytics',
                    'description': 'Implement advanced AI models for early disruption detection and automated response triggers.',
                    'business_case': {
                        'problem_statement': 'Current reactive approach to disruptions results in average 5-day response time and higher impact costs.',
                        'proposed_solution': 'Deploy ML models for 48-hour advance warning and automated response protocols.',
                        'expected_benefits': [
                            'Reduce disruption response time to 24 hours',
                            'Decrease average disruption impact by 50%',
                            'Improve forecast accuracy by 30%'
                        ],
                        'investment_required': 800000,
                        'payback_period_months': 12,
                        'roi_percentage': 320
                    },
                    'implementation_plan': {
                        'phase_1': 'Data integration and model development (Weeks 1-12)',
                        'phase_2': 'System integration and testing (Weeks 13-20)',
                        'phase_3': 'Deployment and optimization (Weeks 21-24)',
                        'total_duration_weeks': 24
                    },
                    'success_metrics': [
                        'Prediction accuracy rate',
                        'Average response time',
                        'Cost savings from early detection'
                    ],
                    'created_at': datetime.now().isoformat()
                },
                {
                    'recommendation_id': 'STRAT_003',
                    'category': 'cost_optimization',
                    'priority': 'medium',
                    'title': 'Optimize Transportation Network',
                    'description': 'Implement dynamic routing and multi-modal transportation to reduce costs and improve resilience.',
                    'business_case': {
                        'problem_statement': 'Transportation costs increased 18% due to route inefficiencies and lack of alternatives.',
                        'proposed_solution': 'Deploy dynamic routing system with sea, air, and land transport optimization.',
                        'expected_benefits': [
                            'Reduce transportation costs by 15%',
                            'Improve delivery reliability by 25%',
                            'Increase route flexibility and alternatives'
                        ],
                        'investment_required': 450000,
                        'payback_period_months': 8,
                        'roi_percentage': 280
                    },
                    'implementation_plan': {
                        'phase_1': 'Route analysis and optimization modeling (Weeks 1-6)',
                        'phase_2': 'Carrier negotiations and system integration (Weeks 7-14)',
                        'phase_3': 'Deployment and performance monitoring (Weeks 15-18)',
                        'total_duration_weeks': 18
                    },
                    'success_metrics': [
                        'Cost per shipment reduction',
                        'On-time delivery improvement',
                        'Route utilization efficiency'
                    ],
                    'created_at': datetime.now().isoformat()
                }
            ]
            
            return json.dumps(strategic_recommendations, indent=2)
            
        except Exception as e:
            logger.error(f"Error generating strategic recommendations: {str(e)}")
            return f"Error generating strategic recommendations: {str(e)}"
    
    def create_agent(self) -> Agent:
        """Create the Executive Dashboard Creator agent"""
        return Agent(
            role="Executive Dashboard Creator",
            goal="Create comprehensive executive dashboards, impact reports, and strategic recommendations for supply chain leadership",
            backstory="""You are a senior business intelligence analyst and executive advisor specializing in supply chain 
            strategy and performance management. You excel at translating complex supply chain data into actionable insights 
            for executive decision-making. Your expertise includes creating compelling visualizations, writing executive-level 
            reports, and developing strategic recommendations that drive business value.""",
            tools=[self.generate_risk_dashboard, self.create_impact_reports, self.generate_strategic_recommendations],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_dashboard_task(self) -> Task:
        """Create the executive dashboard creation task"""
        return Task(
            description="""Create comprehensive executive-level supply chain intelligence deliverables:
            
            1. Generate real-time risk dashboard with key performance indicators
            2. Create detailed disruption impact reports with financial analysis
            3. Develop strategic recommendations with business cases and ROI analysis
            4. Provide executive summaries and actionable insights
            5. Design automated alerts and notifications for critical issues
            
            Focus on:
            - Executive-level KPIs and metrics
            - Financial impact quantification
            - Strategic decision support
            - Risk visualization and trends
            - Performance benchmarking
            - ROI analysis for recommendations
            
            Ensure all deliverables are executive-ready with clear action items.""",
            expected_output="""A comprehensive executive dashboard package containing:
            - Real-time supply chain risk dashboard with KPIs and trends
            - Detailed impact reports for current and predicted disruptions
            - Strategic recommendations with business cases and implementation plans
            - Executive summary highlighting critical issues and decisions required
            - Financial analysis including costs, savings, and ROI projections
            - Performance benchmarks and improvement opportunities
            - Automated alert system for critical risk thresholds
            - Visual analytics and trend analysis for strategic planning""",
            agent=self.create_agent()
        )
    
    def run_dashboard_creation(self) -> Dict[str, Any]:
        """Execute the executive dashboard creation process"""
        try:
            agent = self.create_agent()
            task = self.create_dashboard_task()
            
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "dashboard_report": str(result),
                "agent": "Executive Dashboard Creator"
            }
            
        except Exception as e:
            logger.error(f"Error in dashboard creation: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Executive Dashboard Creator"
            }
