import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Gemini API Configuration
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # News API Configuration
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")
    
    # Weather API Configuration
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    
    # Database Configuration
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://username:password@localhost:5432/supply_chain_db")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
    MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017/supply_chain")
    
    # External APIs
    ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
    SHIPPING_API_KEY = os.getenv("SHIPPING_API_KEY")
    
    # Application Configuration
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Model Configuration
    MODEL_NAME = "gemini-pro"
    TEMPERATURE = 0.7
    MAX_TOKENS = 4000
