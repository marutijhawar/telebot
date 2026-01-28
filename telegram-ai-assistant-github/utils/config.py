"""
Configuration management for the Telegram AI Assistant
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration"""
    
    # Telegram Bot Configuration
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    
    # AI Configuration
    AI_API_KEY = os.getenv('AI_API_KEY')
    AI_MODEL = os.getenv('AI_MODEL', 'llama3-8b-8192')
    
    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///assistant.db')
    
    # Timezone Configuration
    TIMEZONE = os.getenv('TIMEZONE', 'Asia/Kolkata')
    
    @classmethod
    def validate(cls):
        """Validate that all required configuration is present"""
        errors = []
        
        if not cls.TELEGRAM_BOT_TOKEN:
            errors.append("TELEGRAM_BOT_TOKEN is not set")
        
        if not cls.AI_API_KEY:
            errors.append("AI_API_KEY is not set")
        
        if errors:
            raise ValueError(f"Configuration errors: {', '.join(errors)}")
        
        return True


# Validate configuration when module is imported
if __name__ != "__main__":
    try:
        Config.validate()
    except ValueError as e:
        print(f"⚠️  Warning: {e}")
        print("Please copy .env.example to .env and fill in your configuration.")
