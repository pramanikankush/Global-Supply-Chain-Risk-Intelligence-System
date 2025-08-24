from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from models.data_models import Supplier, RiskLevel
from config import Config
import logging
from datetime import datetime
from typing import List, Dict, Any
import json
import yfinance as yf
import requests

logger = logging.getLogger(__name__)

class SupplierRiskAnalyzer:
    def __init__(self):
        self.llm = get_gemini_llm()
        
    @tool("analyze_supplier_financials")
    def analyze_supplier_financials(self, supplier_symbols: str = "AAPL,MSFT,TSLA") -> str:
        """Analyze financial health of public suppliers using stock data"""
        try:
            symbols = supplier_symbols.split(',')
            financial_data = []
            
            for symbol in symbols:
                try:
                    ticker = yf.Ticker(symbol.strip())
                    info = ticker.info
                    hist = ticker.history(period="1mo")
                    
                    if not hist.empty:
                        current_price = hist['Close'].iloc[-1]
                        month_change = ((current_price - hist['Close'].iloc[0]) / hist['Close'].iloc[0]) * 100
                        
                        financial_data.append({
                            'symbol': symbol.strip(),
                            'company_name': info.get('longName', 'N/A'),
                            'current_price': float(current_price),
                            'market_cap': info.get('marketCap', 0),
                            'debt_to_equity': info.get('debtToEquity', 0),
                            'current_ratio': info.get('currentRatio', 0),
                            'profit_margin': info.get('profitMargins', 0),
                            'month_change_percent': float(month_change),
                            'sector': info.get('sector', 'N/A'),
                            'country': info.get('country', 'N/A'),
                            'timestamp': datetime.now().isoformat()
                        })
                except Exception as e:
                    logger.error(f"Error analyzing {symbol}: {str(e)}")
            
            return json.dumps(financial_data, indent=2)
            
        except Exception as e:
            logger.error(f"Error in financial analysis: {str(e)}")
            return f"Error in financial analysis: {str(e)}"
    
    @tool("assess_geographical_risks")
    def assess_geographical_risks(self, regions: str = "China,India,Mexico,Vietnam,Thailand") -> str:
        """Assess geographical and political risks for supplier regions"""
        try:
            region_list = regions.split(',')
            risk_assessments = []
            
            for region in region_list:
                # Mock risk assessment - in real implementation, would use political risk APIs
                risk_factors = {
                    'China': {'political_stability': 7, 'trade_policy_risk': 6, 'infrastructure': 9, 'labor_cost': 8},
                    'India': {'political_stability': 6, 'trade_policy_risk': 5, 'infrastructure': 6, 'labor_cost': 9},
                    'Mexico': {'political_stability': 5, 'trade_policy_risk': 4, 'infrastructure': 7, 'labor_cost': 7},
                    'Vietnam': {'political_stability': 7, 'trade_policy_risk': 3, 'infrastructure': 6, 'labor_cost': 9},
                    'Thailand': {'political_stability': 6, 'trade_policy_risk': 3, 'infrastructure': 7, 'labor_cost': 8}
                }
                
                region_clean = region.strip()
                if region_clean in risk_factors:
                    factors = risk_factors[region_clean]
                    overall_risk = sum(factors.values()) / len(factors)
                    
                    risk_assessments.append({
                        'region': region_clean,
                        'overall_risk_score': round(overall_risk, 2),
                        'risk_factors': factors,
                        'risk_level': 'low' if overall_risk >= 7 else 'medium' if overall_risk >= 5 else 'high',
                        'timestamp': datetime.now().isoformat()
                    })
            
            return json.dumps(risk_assessments, indent=2)
            
        except Exception as e:
            logger.error(f"Error in geographical risk assessment: {str(e)}")
            return f"Error in geographical risk assessment: {str(e)}"
    
    @tool("monitor_compliance_status")
    def monitor_compliance_status(self, supplier_ids: str = "SUP001,SUP002,SUP003") -> str:
        """Monitor supplier compliance and quality metrics"""
        try:
            suppliers = supplier_ids.split(',')
            compliance_data = []
            
            for supplier_id in suppliers:
                # Mock compliance data - in real implementation, would connect to compliance databases
                compliance_data.append({
                    'supplier_id': supplier_id.strip(),
                    'iso_certification': 'ISO 9001:2015',
                    'environmental_compliance': 'Compliant',
                    'labor_standards': 'Verified',
                    'quality_score': 8.5,
                    'audit_date': '2024-01-15',
                    'next_audit_due': '2024-07-15',
                    'compliance_issues': [],
                    'certification_expiry': '2025-01-15',
                    'timestamp': datetime.now().isoformat()
                })
            
            return json.dumps(compliance_data, indent=2)
            
        except Exception as e:
            logger.error(f"Error monitoring compliance: {str(e)}")
            return f"Error monitoring compliance: {str(e)}"
    
    def create_agent(self) -> Agent:
        """Create the Supplier Risk Analyzer agent"""
        return Agent(
            role="Supplier Risk Analyzer",
            goal="Analyze supplier financial health, operational risks, and compliance status to identify potential supply chain vulnerabilities",
            backstory="""You are a senior supply chain risk analyst with expertise in financial analysis, 
            geopolitical risk assessment, and supplier evaluation. You specialize in identifying early warning 
            signs of supplier distress, evaluating geographical risks, and ensuring compliance standards. 
            Your analysis helps companies make informed decisions about supplier relationships and risk mitigation.""",
            tools=[self.analyze_supplier_financials, self.assess_geographical_risks, self.monitor_compliance_status],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_analysis_task(self) -> Task:
        """Create the supplier risk analysis task"""
        return Task(
            description="""Conduct comprehensive supplier risk analysis:
            
            1. Analyze financial health of key suppliers using available financial data
            2. Assess geographical and political risks for supplier regions
            3. Monitor compliance status and quality metrics
            4. Evaluate operational capacity and reliability
            5. Identify potential risk factors and early warning indicators
            
            Focus on:
            - Financial stability indicators (debt ratios, profitability, cash flow)
            - Political and economic stability of supplier regions
            - Compliance with international standards and regulations
            - Operational capacity and scalability
            - Alternative supplier availability
            - Historical performance and reliability metrics
            
            Provide risk scores and recommendations for each supplier.""",
            expected_output="""A comprehensive supplier risk assessment report containing:
            - Financial health analysis for each supplier with risk scores
            - Geographical risk assessment for supplier regions
            - Compliance status and quality metrics
            - Overall risk rating for each supplier (Low/Medium/High/Critical)
            - Identification of high-risk suppliers requiring immediate attention
            - Recommendations for risk mitigation strategies
            - Alternative supplier suggestions where applicable""",
            agent=self.create_agent()
        )
    
    def run_analysis(self) -> Dict[str, Any]:
        """Execute the supplier risk analysis process"""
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
                "agent": "Supplier Risk Analyzer"
            }
            
        except Exception as e:
            logger.error(f"Error in supplier risk analysis: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Supplier Risk Analyzer"
            }
