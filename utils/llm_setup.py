from langchain_google_genai import ChatGoogleGenerativeAI
from config import Config
import logging

logger = logging.getLogger(__name__)

def get_gemini_llm():
    """Initialize and return Gemini LLM instance"""
    try:
        if not Config.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        llm = ChatGoogleGenerativeAI(
            model=Config.MODEL_NAME,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE,
            max_output_tokens=Config.MAX_TOKENS,
            convert_system_message_to_human=True
        )
        
        logger.info(f"Gemini LLM initialized successfully with model: {Config.MODEL_NAME}")
        return llm
        
    except Exception as e:
        logger.error(f"Failed to initialize Gemini LLM: {str(e)}")
        raise

def test_llm_connection():
    """Test the LLM connection"""
    try:
        llm = get_gemini_llm()
        response = llm.invoke("Hello, this is a test message.")
        logger.info("LLM connection test successful")
        return True
    except Exception as e:
        logger.error(f"LLM connection test failed: {str(e)}")
        return False
