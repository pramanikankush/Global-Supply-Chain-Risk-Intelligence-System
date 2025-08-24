from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from models.data_models import MitigationStrategy, RiskLevel
from config import Config
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json

logger = logging.getLogger(__name__)

class MitigationStrategyGenerator:
    def __init__(self):
        self.llm = get_gemini_llm()
        
    @tool("generate_diversification_strategies")
    def generate_diversification_strategies(self, risk_data: str = "") -> str:
        """Generate supply chain diversification strategies"""
        try:
            diversification_strategies = [
                {
                    'strategy_id': 'DIV_001',
                    'strategy_type': 'geographical_diversification',
                    'title': 'Multi-Region Supplier Network',
                    'description': 'Establish suppliers across 3+ geographical regions to reduce concentration risk',
                    'implementation_steps': [
                        'Identify potential suppliers in target regions',
                        'Conduct supplier qualification assessments',
                        'Negotiate contracts with backup suppliers',
                        'Implement gradual volume allocation'
                    ],
                    'implementation_cost': 250000,
                    'expected_roi': 180,
                    'implementation_time_weeks': 16,
                    'risk_reduction_percentage': 35,
                    'applicable_scenarios': ['natural_disasters', 'geopolitical_tensions', 'regional_disruptions'],
                    'priority_score': 8.5,
                    'success_metrics': ['Supplier count per region', 'Volume distribution ratio', 'Response time to disruptions']
                },
                {
                    'strategy_id': 'DIV_002',
                    'strategy_type': 'product_diversification',
                    'title': 'Alternative Material Sourcing',
                    'description': 'Develop alternative materials and components to reduce dependency on single sources',
                    'implementation_steps': [
                        'Research alternative materials and specifications',
                        'Test compatibility and quality standards',
                        'Update product designs and documentation',
                        'Establish new supplier relationships'
                    ],
                    'implementation_cost': 180000,
                    'expected_roi': 220,
                    'implementation_time_weeks': 20,
                    'risk_reduction_percentage': 28,
                    'applicable_scenarios': ['supplier_bankruptcy', 'material_shortages', 'quality_issues'],
                    'priority_score': 7.8,
                    'success_metrics': ['Alternative material adoption rate', 'Cost variance', 'Quality consistency']
                },
                {
                    'strategy_id': 'DIV_003',
                    'strategy_type': 'transportation_diversification',
                    'title': 'Multi-Modal Transportation Network',
                    'description': 'Establish multiple transportation modes and routes for critical shipments',
                    'implementation_steps': [
                        'Map current transportation dependencies',
                        'Identify alternative routes and modes',
                        'Negotiate contracts with multiple carriers',
                        'Implement route optimization system'
                    ],
                    'implementation_cost': 320000,
                    'expected_roi': 165,
                    'implementation_time_weeks': 12,
                    'risk_reduction_percentage': 42,
                    'applicable_scenarios': ['port_congestion', 'carrier_strikes', 'route_disruptions'],
                    'priority_score': 9.2,
                    'success_metrics': ['Route redundancy ratio', 'Average transit time', 'Cost per shipment']
                }
            ]
            
            # Add timestamp to each strategy
            for strategy in diversification_strategies:
                strategy['created_at'] = datetime.now().isoformat()
                strategy['last_updated'] = datetime.now().isoformat()
            
            return json.dumps(diversification_strategies, indent=2)
            
        except Exception as e:
            logger.error(f"Error generating diversification strategies: {str(e)}")
            return f"Error generating diversification strategies: {str(e)}"
    
    @tool("optimize_inventory_strategies")
    def optimize_inventory_strategies(self, inventory_data: str = "") -> str:
        """Generate inventory optimization and safety stock strategies"""
        try:
            inventory_strategies = [
                {
                    'strategy_id': 'INV_001',
                    'strategy_type': 'safety_stock_optimization',
                    'title': 'Dynamic Safety Stock Management',
                    'description': 'Implement AI-driven safety stock levels based on demand variability and supply risk',
                    'implementation_steps': [
                        'Analyze historical demand patterns',
                        'Implement demand forecasting algorithms',
                        'Calculate optimal safety stock levels',
                        'Set up automated reorder triggers'
                    ],
                    'implementation_cost': 150000,
                    'expected_roi': 280,
                    'implementation_time_weeks': 8,
                    'risk_reduction_percentage': 25,
                    'applicable_scenarios': ['demand_spikes', 'supplier_delays', 'seasonal_variations'],
                    'priority_score': 8.0,
                    'inventory_categories': ['critical_components', 'long_lead_items', 'seasonal_products'],
                    'cost_impact': 'Reduced carrying costs by 15%, improved service levels by 22%'
                },
                {
                    'strategy_id': 'INV_002',
                    'strategy_type': 'strategic_stockpiling',
                    'title': 'Critical Component Reserves',
                    'description': 'Maintain strategic reserves of critical components with high supply risk',
                    'implementation_steps': [
                        'Identify critical components with supply risk',
                        'Calculate optimal reserve quantities',
                        'Establish secure storage facilities',
                        'Implement rotation and refresh protocols'
                    ],
                    'implementation_cost': 400000,
                    'expected_roi': 195,
                    'implementation_time_weeks': 14,
                    'risk_reduction_percentage': 45,
                    'applicable_scenarios': ['supplier_disruptions', 'material_shortages', 'geopolitical_events'],
                    'priority_score': 9.5,
                    'inventory_categories': ['semiconductors', 'rare_earth_materials', 'specialized_components'],
                    'cost_impact': 'Insurance against supply disruptions, estimated savings of $2M+ per major disruption'
                },
                {
                    'strategy_id': 'INV_003',
                    'strategy_type': 'distributed_inventory',
                    'title': 'Regional Distribution Network',
                    'description': 'Distribute inventory across multiple regional hubs to reduce concentration risk',
                    'implementation_steps': [
                        'Analyze optimal hub locations',
                        'Establish regional distribution centers',
                        'Implement inventory allocation algorithms',
                        'Set up inter-hub transfer protocols'
                    ],
                    'implementation_cost': 750000,
                    'expected_roi': 145,
                    'implementation_time_weeks': 24,
                    'risk_reduction_percentage': 38,
                    'applicable_scenarios': ['regional_disasters', 'transportation_disruptions', 'facility_outages'],
                    'priority_score': 7.5,
                    'inventory_categories': ['finished_goods', 'fast_moving_items', 'customer_specific_products'],
                    'cost_impact': 'Improved delivery times by 30%, reduced logistics costs by 12%'
                }
            ]
            
            # Add timestamp and additional metrics
            for strategy in inventory_strategies:
                strategy['created_at'] = datetime.now().isoformat()
                strategy['last_updated'] = datetime.now().isoformat()
                strategy['payback_period_months'] = round(strategy['implementation_cost'] / (strategy['implementation_cost'] * strategy['expected_roi'] / 100 / 12), 1)
            
            return json.dumps(inventory_strategies, indent=2)
            
        except Exception as e:
            logger.error(f"Error generating inventory strategies: {str(e)}")
            return f"Error generating inventory strategies: {str(e)}"
    
    @tool("develop_contingency_plans")
    def develop_contingency_plans(self, scenario_data: str = "") -> str:
        """Develop contingency plans for various disruption scenarios"""
        try:
            contingency_plans = [
                {
                    'plan_id': 'CONT_001',
                    'scenario_type': 'natural_disaster',
                    'title': 'Natural Disaster Response Plan',
                    'description': 'Comprehensive response plan for natural disasters affecting supply chain operations',
                    'trigger_conditions': [
                        'Weather alerts in supplier regions',
                        'Government disaster declarations',
                        'Supplier communication disruptions'
                    ],
                    'immediate_actions': [
                        'Activate crisis management team',
                        'Contact all suppliers in affected region',
                        'Assess inventory levels and requirements',
                        'Implement alternative sourcing protocols'
                    ],
                    'short_term_actions': [
                        'Redirect orders to backup suppliers',
                        'Expedite critical shipments',
                        'Communicate with customers about potential delays',
                        'Monitor recovery progress'
                    ],
                    'long_term_actions': [
                        'Evaluate supplier recovery capabilities',
                        'Reassess regional risk profiles',
                        'Update supplier qualification criteria',
                        'Strengthen disaster preparedness measures'
                    ],
                    'estimated_response_time_hours': 4,
                    'estimated_recovery_time_days': 14,
                    'cost_estimate': 180000,
                    'success_criteria': ['Supply continuity maintained', 'Customer impact minimized', 'Recovery time under 2 weeks']
                },
                {
                    'plan_id': 'CONT_002',
                    'scenario_type': 'cyber_attack',
                    'title': 'Cyber Security Incident Response',
                    'description': 'Response plan for cyber attacks affecting supply chain systems and communications',
                    'trigger_conditions': [
                        'System intrusion detected',
                        'Supplier system compromises',
                        'Communication system failures'
                    ],
                    'immediate_actions': [
                        'Isolate affected systems',
                        'Activate backup communication channels',
                        'Switch to manual processes',
                        'Notify cybersecurity team and authorities'
                    ],
                    'short_term_actions': [
                        'Assess data integrity and security',
                        'Implement temporary workarounds',
                        'Coordinate with suppliers on alternative communication',
                        'Monitor for additional threats'
                    ],
                    'long_term_actions': [
                        'Restore systems from clean backups',
                        'Strengthen cybersecurity measures',
                        'Update incident response procedures',
                        'Conduct security training for suppliers'
                    ],
                    'estimated_response_time_hours': 2,
                    'estimated_recovery_time_days': 7,
                    'cost_estimate': 250000,
                    'success_criteria': ['Data integrity maintained', 'Operations restored within 1 week', 'No customer data compromised']
                },
                {
                    'plan_id': 'CONT_003',
                    'scenario_type': 'pandemic',
                    'title': 'Pandemic Business Continuity Plan',
                    'description': 'Comprehensive plan for maintaining operations during pandemic conditions',
                    'trigger_conditions': [
                        'WHO pandemic declaration',
                        'Government lockdown orders',
                        'Significant workforce unavailability'
                    ],
                    'immediate_actions': [
                        'Implement remote work protocols',
                        'Assess critical workforce availability',
                        'Review supplier operational status',
                        'Activate essential operations only'
                    ],
                    'short_term_actions': [
                        'Prioritize critical product lines',
                        'Implement health and safety protocols',
                        'Adjust production schedules',
                        'Communicate with stakeholders'
                    ],
                    'long_term_actions': [
                        'Develop resilient operating models',
                        'Strengthen digital capabilities',
                        'Build pandemic-resistant supply networks',
                        'Update business continuity plans'
                    ],
                    'estimated_response_time_hours': 8,
                    'estimated_recovery_time_days': 30,
                    'cost_estimate': 500000,
                    'success_criteria': ['Essential operations maintained', 'Employee safety ensured', 'Customer commitments met']
                }
            ]
            
            # Add timestamp and additional details
            for plan in contingency_plans:
                plan['created_at'] = datetime.now().isoformat()
                plan['last_updated'] = datetime.now().isoformat()
                plan['review_frequency'] = 'quarterly'
                plan['responsible_team'] = 'Supply Chain Risk Management'
            
            return json.dumps(contingency_plans, indent=2)
            
        except Exception as e:
            logger.error(f"Error developing contingency plans: {str(e)}")
            return f"Error developing contingency plans: {str(e)}"
    
    def create_agent(self) -> Agent:
        """Create the Mitigation Strategy Generator agent"""
        return Agent(
            role="Mitigation Strategy Generator",
            goal="Generate comprehensive supply chain risk mitigation strategies, optimization recommendations, and contingency plans",
            backstory="""You are a strategic supply chain consultant with expertise in risk mitigation, business continuity planning, 
            and operational optimization. You specialize in developing comprehensive strategies that reduce supply chain vulnerabilities 
            while maintaining operational efficiency and cost-effectiveness. Your recommendations are based on industry best practices, 
            quantitative analysis, and proven risk management frameworks.""",
            tools=[self.generate_diversification_strategies, self.optimize_inventory_strategies, self.develop_contingency_plans],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_strategy_task(self) -> Task:
        """Create the mitigation strategy generation task"""
        return Task(
            description="""Generate comprehensive supply chain risk mitigation strategies:
            
            1. Develop supply chain diversification strategies to reduce concentration risks
            2. Create inventory optimization and safety stock strategies
            3. Design contingency plans for various disruption scenarios
            4. Provide cost-benefit analysis for each recommended strategy
            5. Prioritize strategies based on impact and implementation feasibility
            
            Focus on:
            - Geographical and supplier diversification
            - Inventory optimization and strategic stockpiling
            - Transportation and logistics redundancy
            - Technology and process improvements
            - Business continuity and disaster recovery
            - Cost optimization and ROI maximization
            
            Ensure strategies are practical, measurable, and aligned with business objectives.""",
            expected_output="""A comprehensive mitigation strategy portfolio containing:
            - Diversification strategies with implementation roadmaps
            - Inventory optimization recommendations with cost-benefit analysis
            - Detailed contingency plans for major disruption scenarios
            - Priority ranking of strategies based on impact and feasibility
            - Implementation timelines and resource requirements
            - Success metrics and performance indicators
            - Cost estimates and expected ROI for each strategy
            - Risk reduction quantification and effectiveness measures""",
            agent=self.create_agent()
        )
    
    def run_strategy_generation(self) -> Dict[str, Any]:
        """Execute the mitigation strategy generation process"""
        try:
            agent = self.create_agent()
            task = self.create_strategy_task()
            
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "strategy_report": str(result),
                "agent": "Mitigation Strategy Generator"
            }
            
        except Exception as e:
            logger.error(f"Error in strategy generation: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Mitigation Strategy Generator"
            }
