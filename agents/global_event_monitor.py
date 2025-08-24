from crewai import Agent, Task, Crew
from crewai_tools import tool
from utils.llm_setup import get_gemini_llm
from utils.web_scraper import WebScraper
from models.data_models import GlobalEvent, EventType, RiskLevel
from config import Config
import logging
from datetime import datetime
from typing import List, Dict, Any
import json

logger = logging.getLogger(__name__)

class GlobalEventMonitor:
    def __init__(self):
        self.llm = get_gemini_llm()
        self.scraper = WebScraper()
        
    @tool("scrape_global_news")
    def scrape_global_news(self) -> str:
        """Scrape global news from multiple international sources"""
        try:
            articles = self.scraper.scrape_news_sources()
            return json.dumps(articles, indent=2)
        except Exception as e:
            logger.error(f"Error scraping news: {str(e)}")
            return f"Error scraping news: {str(e)}"
    
    @tool("get_weather_alerts")
    def get_weather_alerts(self, locations: str = "Shanghai,Los Angeles,Rotterdam,Hamburg,Singapore") -> str:
        """Get weather data and alerts for major shipping locations"""
        try:
            location_list = locations.split(',')
            weather_data = self.scraper.get_weather_data(Config.OPENWEATHER_API_KEY, location_list)
            return json.dumps(weather_data, indent=2)
        except Exception as e:
            logger.error(f"Error getting weather data: {str(e)}")
            return f"Error getting weather data: {str(e)}"
    
    @tool("monitor_shipping_ports")
    def monitor_shipping_ports(self) -> str:
        """Monitor shipping ports for congestion and delays"""
        try:
            shipping_data = self.scraper.get_shipping_data()
            return json.dumps(shipping_data, indent=2)
        except Exception as e:
            logger.error(f"Error getting shipping data: {str(e)}")
            return f"Error getting shipping data: {str(e)}"
    
    def create_agent(self) -> Agent:
        """Create the Global Event Monitor agent"""
        return Agent(
            role="Global Event Monitor",
            goal="Monitor global events, weather, and geopolitical situations that could impact supply chains",
            backstory="""You are an expert intelligence analyst specializing in global supply chain monitoring. 
            You continuously scan international news, weather patterns, geopolitical events, and maritime data 
            to identify potential disruptions to global supply chains. Your analysis helps predict and prepare 
            for supply chain risks before they become critical issues.""",
            tools=[self.scrape_global_news, self.get_weather_alerts, self.monitor_shipping_ports],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
    
    def create_monitoring_task(self) -> Task:
        """Create the global monitoring task"""
        return Task(
            description="""Monitor global events and conditions that could impact supply chains:
            
            1. Scrape international news sources for supply chain relevant events
            2. Check weather conditions and alerts for major shipping routes and ports
            3. Monitor shipping port congestion and delays
            4. Identify geopolitical events that could affect trade routes
            5. Analyze the potential impact of each event on global supply chains
            
            Focus on events related to:
            - Natural disasters and extreme weather
            - Geopolitical tensions and trade disputes
            - Port strikes and labor issues
            - Infrastructure disruptions
            - Economic policy changes
            - Pandemic or health-related restrictions
            
            Provide a comprehensive report with risk assessments for each identified event.""",
            expected_output="""A detailed monitoring report containing:
            - List of current global events affecting supply chains
            - Weather alerts and conditions for major shipping locations
            - Port congestion levels and shipping delays
            - Risk assessment for each identified event (Low/Medium/High/Critical)
            - Potential impact on specific supply chain routes or regions
            - Recommended monitoring priorities for the next 24-48 hours""",
            agent=self.create_agent()
        )
    
    def run_monitoring(self) -> Dict[str, Any]:
        """Execute the global event monitoring process"""
        try:
            agent = self.create_agent()
            task = self.create_monitoring_task()
            
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "monitoring_report": str(result),
                "agent": "Global Event Monitor"
            }
            
        except Exception as e:
            logger.error(f"Error in global event monitoring: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.now().isoformat(),
                "error": str(e),
                "agent": "Global Event Monitor"
            }
