import requests
from bs4 import BeautifulSoup
import asyncio
import aiohttp
from typing import List, Dict, Any
import logging
from datetime import datetime
import json
import time

logger = logging.getLogger(__name__)

class WebScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def scrape_news_sources(self) -> List[Dict[str, Any]]:
        """Scrape news from multiple sources"""
        news_sources = [
            {
                'name': 'Reuters Business',
                'url': 'https://www.reuters.com/business/',
                'selector': 'article'
            },
            {
                'name': 'BBC Business',
                'url': 'https://www.bbc.com/news/business',
                'selector': 'article'
            }
        ]
        
        all_articles = []
        
        for source in news_sources:
            try:
                articles = self._scrape_single_source(source)
                all_articles.extend(articles)
                time.sleep(1)  # Rate limiting
            except Exception as e:
                logger.error(f"Failed to scrape {source['name']}: {str(e)}")
        
        return all_articles
    
    def _scrape_single_source(self, source: Dict[str, str]) -> List[Dict[str, Any]]:
        """Scrape a single news source"""
        try:
            response = self.session.get(source['url'], timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            articles = soup.select(source['selector'])
            
            parsed_articles = []
            for article in articles[:10]:  # Limit to 10 articles per source
                title_elem = article.find(['h1', 'h2', 'h3', 'h4'])
                link_elem = article.find('a')
                
                if title_elem and link_elem:
                    title = title_elem.get_text(strip=True)
                    link = link_elem.get('href', '')
                    
                    if link.startswith('/'):
                        link = source['url'].rstrip('/') + link
                    
                    parsed_articles.append({
                        'title': title,
                        'url': link,
                        'source': source['name'],
                        'scraped_at': datetime.now().isoformat(),
                        'content_preview': title[:200]
                    })
            
            return parsed_articles
            
        except Exception as e:
            logger.error(f"Error scraping {source['url']}: {str(e)}")
            return []
    
    def get_weather_data(self, api_key: str, locations: List[str]) -> List[Dict[str, Any]]:
        """Get weather data for multiple locations"""
        weather_data = []
        
        for location in locations:
            try:
                url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
                response = self.session.get(url, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    weather_data.append({
                        'location': location,
                        'temperature': data['main']['temp'],
                        'description': data['weather'][0]['description'],
                        'humidity': data['main']['humidity'],
                        'wind_speed': data['wind']['speed'],
                        'timestamp': datetime.now().isoformat()
                    })
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                logger.error(f"Failed to get weather for {location}: {str(e)}")
        
        return weather_data
    
    def get_shipping_data(self) -> List[Dict[str, Any]]:
        """Get shipping and port data (mock implementation)"""
        # In a real implementation, this would connect to maritime APIs
        mock_shipping_data = [
            {
                'port': 'Shanghai',
                'congestion_level': 'medium',
                'avg_wait_time_hours': 24,
                'vessel_count': 156,
                'timestamp': datetime.now().isoformat()
            },
            {
                'port': 'Los Angeles',
                'congestion_level': 'high',
                'avg_wait_time_hours': 48,
                'vessel_count': 89,
                'timestamp': datetime.now().isoformat()
            },
            {
                'port': 'Rotterdam',
                'congestion_level': 'low',
                'avg_wait_time_hours': 12,
                'vessel_count': 67,
                'timestamp': datetime.now().isoformat()
            }
        ]
        
        return mock_shipping_data
