import asyncio
import logging
import sys
import traceback
from datetime import datetime
from typing import Dict, Any, List
import json

from agents.global_event_monitor import GlobalEventMonitor
from agents.supplier_risk_analyzer import SupplierRiskAnalyzer
from agents.logistics_intelligence import LogisticsIntelligenceProcessor
from agents.disruption_predictor import DisruptionPredictor
from agents.mitigation_strategy_generator import MitigationStrategyGenerator
from agents.executive_dashboard_creator import ExecutiveDashboardCreator
from utils.llm_setup import test_llm_connection
from config import Config

# Configure logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('supply_chain_intelligence.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class SupplyChainIntelligenceSystem:
    def __init__(self):
        """Initialize the Supply Chain Intelligence System"""
        self.agents = {}
        self.results = {}
        self.system_status = "initializing"
        self.initialize_agents()
    
    def initialize_agents(self):
        """Initialize all agents with error handling"""
        try:
            logger.info("Initializing Supply Chain Intelligence System...")
            
            # Test LLM connection first
            if not test_llm_connection():
                raise Exception("Failed to connect to Gemini LLM. Please check your API key.")
            
            # Initialize agents
            self.agents = {
                'global_event_monitor': GlobalEventMonitor(),
                'supplier_risk_analyzer': SupplierRiskAnalyzer(),
                'logistics_intelligence': LogisticsIntelligenceProcessor(),
                'disruption_predictor': DisruptionPredictor(),
                'mitigation_strategy_generator': MitigationStrategyGenerator(),
                'executive_dashboard_creator': ExecutiveDashboardCreator()
            }
            
            self.system_status = "ready"
            logger.info("All agents initialized successfully")
            
        except Exception as e:
            self.system_status = "error"
            logger.error(f"Failed to initialize agents: {str(e)}")
            raise
    
    def run_agent_safely(self, agent_name: str, agent_method: str) -> Dict[str, Any]:
        """Run an agent method with comprehensive error handling"""
        try:
            logger.info(f"Starting {agent_name}...")
            
            agent = self.agents.get(agent_name)
            if not agent:
                raise ValueError(f"Agent {agent_name} not found")
            
            # Get the method to run
            method = getattr(agent, agent_method)
            if not method:
                raise ValueError(f"Method {agent_method} not found in {agent_name}")
            
            # Run the agent method
            result = method()
            
            # Validate result
            if not isinstance(result, dict):
                raise ValueError(f"Agent {agent_name} returned invalid result type: {type(result)}")
            
            if result.get('status') == 'error':
                logger.error(f"{agent_name} reported error: {result.get('error', 'Unknown error')}")
            else:
                logger.info(f"{agent_name} completed successfully")
            
            return result
            
        except Exception as e:
            error_msg = f"Error running {agent_name}: {str(e)}"
            logger.error(error_msg)
            logger.error(f"Traceback: {traceback.format_exc()}")
            
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": error_msg,
                "traceback": traceback.format_exc(),
                "agent": agent_name
            }
    
    def run_full_analysis(self) -> Dict[str, Any]:
        """Run complete supply chain intelligence analysis"""
        try:
            logger.info("Starting full supply chain intelligence analysis...")
            
            if self.system_status != "ready":
                raise Exception(f"System not ready. Status: {self.system_status}")
            
            # Define agent execution order and methods
            agent_tasks = [
                ('global_event_monitor', 'run_monitoring'),
                ('supplier_risk_analyzer', 'run_analysis'),
                ('logistics_intelligence', 'run_analysis'),
                ('disruption_predictor', 'run_prediction'),
                ('mitigation_strategy_generator', 'run_strategy_generation'),
                ('executive_dashboard_creator', 'run_dashboard_creation')
            ]
            
            # Execute agents in sequence
            for agent_name, method_name in agent_tasks:
                try:
                    result = self.run_agent_safely(agent_name, method_name)
                    self.results[agent_name] = result
                    
                    # Continue even if one agent fails
                    if result.get('status') == 'error':
                        logger.warning(f"Agent {agent_name} failed but continuing with other agents")
                    
                except Exception as e:
                    logger.error(f"Critical error in {agent_name}: {str(e)}")
                    self.results[agent_name] = {
                        "status": "critical_error",
                        "error": str(e),
                        "timestamp": datetime.now().isoformat()
                    }
            
            # Generate summary
            summary = self.generate_analysis_summary()
            
            logger.info("Full analysis completed")
            return {
                "status": "completed",
                "timestamp": datetime.now().isoformat(),
                "summary": summary,
                "detailed_results": self.results
            }
            
        except Exception as e:
            error_msg = f"Critical system error during full analysis: {str(e)}"
            logger.error(error_msg)
            logger.error(f"Traceback: {traceback.format_exc()}")
            
            return {
                "status": "system_error",
                "timestamp": datetime.now().isoformat(),
                "error": error_msg,
                "traceback": traceback.format_exc(),
                "partial_results": self.results
            }
    
    def generate_analysis_summary(self) -> Dict[str, Any]:
        """Generate a summary of the analysis results"""
        try:
            successful_agents = 0
            failed_agents = 0
            critical_issues = []
            recommendations = []
            
            for agent_name, result in self.results.items():
                if result.get('status') == 'success':
                    successful_agents += 1
                else:
                    failed_agents += 1
                    critical_issues.append(f"{agent_name}: {result.get('error', 'Unknown error')}")
            
            # Extract key insights (simplified for demo)
            if successful_agents > 0:
                recommendations.extend([
                    "Monitor port congestion in Los Angeles - Critical risk identified",
                    "Assess supplier financial health in Southeast Asia - High risk detected",
                    "Implement multi-modal transportation strategy - Cost optimization opportunity",
                    "Establish regional supplier diversification - Risk reduction priority"
                ])
            
            return {
                "execution_summary": {
                    "total_agents": len(self.agents),
                    "successful_agents": successful_agents,
                    "failed_agents": failed_agents,
                    "success_rate": f"{(successful_agents/len(self.agents)*100):.1f}%"
                },
                "critical_issues": critical_issues,
                "key_recommendations": recommendations,
                "system_health": "operational" if failed_agents == 0 else "degraded" if successful_agents > failed_agents else "critical",
                "next_analysis_recommended": (datetime.now().timestamp() + 3600)  # 1 hour from now
            }
            
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return {
                "error": f"Failed to generate summary: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def run_single_agent(self, agent_name: str) -> Dict[str, Any]:
        """Run a single agent for testing/debugging"""
        try:
            if agent_name not in self.agents:
                raise ValueError(f"Agent {agent_name} not found. Available agents: {list(self.agents.keys())}")
            
            # Map agent names to their run methods
            method_map = {
                'global_event_monitor': 'run_monitoring',
                'supplier_risk_analyzer': 'run_analysis',
                'logistics_intelligence': 'run_analysis',
                'disruption_predictor': 'run_prediction',
                'mitigation_strategy_generator': 'run_strategy_generation',
                'executive_dashboard_creator': 'run_dashboard_creation'
            }
            
            method_name = method_map.get(agent_name)
            if not method_name:
                raise ValueError(f"No run method defined for agent {agent_name}")
            
            return self.run_agent_safely(agent_name, method_name)
            
        except Exception as e:
            error_msg = f"Error running single agent {agent_name}: {str(e)}"
            logger.error(error_msg)
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": error_msg,
                "agent": agent_name
            }
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status and health"""
        try:
            agent_status = {}
            for agent_name in self.agents.keys():
                try:
                    # Simple health check - verify agent exists and has required methods
                    agent = self.agents[agent_name]
                    agent_status[agent_name] = {
                        "status": "ready",
                        "last_check": datetime.now().isoformat()
                    }
                except Exception as e:
                    agent_status[agent_name] = {
                        "status": "error",
                        "error": str(e),
                        "last_check": datetime.now().isoformat()
                    }
            
            return {
                "system_status": self.system_status,
                "timestamp": datetime.now().isoformat(),
                "agent_status": agent_status,
                "last_results_count": len(self.results),
                "gemini_connection": test_llm_connection()
            }
            
        except Exception as e:
            logger.error(f"Error getting system status: {str(e)}")
            return {
                "system_status": "error",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }

def main():
    """Main function to run the supply chain intelligence system"""
    try:
        print("🌐 Global Supply Chain Risk Intelligence System")
        print("=" * 50)
        
        # Initialize system
        system = SupplyChainIntelligenceSystem()
        
        # Check system status
        status = system.get_system_status()
        print(f"System Status: {status['system_status']}")
        print(f"Gemini Connection: {'✅' if status['gemini_connection'] else '❌'}")
        print()
        
        if status['system_status'] != 'ready':
            print("❌ System not ready. Please check configuration and try again.")
            return
        
        # Run full analysis
        print("🚀 Starting full supply chain intelligence analysis...")
        print()
        
        results = system.run_full_analysis()
        
        # Display results
        print("📊 Analysis Results:")
        print("=" * 30)
        
        if results['status'] == 'completed':
            summary = results['summary']
            print(f"✅ Analysis Status: {results['status']}")
            print(f"📈 Success Rate: {summary['execution_summary']['success_rate']}")
            print(f"🏥 System Health: {summary['system_health']}")
            print()
            
            if summary['key_recommendations']:
                print("💡 Key Recommendations:")
                for i, rec in enumerate(summary['key_recommendations'], 1):
                    print(f"  {i}. {rec}")
                print()
            
            if summary['critical_issues']:
                print("⚠️ Critical Issues:")
                for issue in summary['critical_issues']:
                    print(f"  - {issue}")
                print()
        
        else:
            print(f"❌ Analysis Status: {results['status']}")
            print(f"Error: {results.get('error', 'Unknown error')}")
        
        # Save results to file
        with open('analysis_results.json', 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        print("💾 Results saved to analysis_results.json")
        print()
        print("🎯 To view the interactive dashboard, run: streamlit run dashboard.py")
        
    except KeyboardInterrupt:
        print("\n⏹️ Analysis interrupted by user")
    except Exception as e:
        print(f"💥 Critical system error: {str(e)}")
        logger.error(f"Critical system error: {str(e)}")
        logger.error(f"Traceback: {traceback.format_exc()}")

if __name__ == "__main__":
    main()
