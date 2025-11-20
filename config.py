import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    REDSHIFT_HOST = os.getenv("REDSHIFT_HOST")
    REDSHIFT_PORT = os.getenv("REDSHIFT_PORT", "5439")
    REDSHIFT_DB = os.getenv("REDSHIFT_DB")
    REDSHIFT_USER = os.getenv("REDSHIFT_USER")
    REDSHIFT_PASSWORD = os.getenv("REDSHIFT_PASSWORD")
    
    # LLM Configuration (using Google Gemini as default for this example)
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    @staticmethod
    def get_db_url():
        return f"postgresql+psycopg2://{Config.REDSHIFT_USER}:{Config.REDSHIFT_PASSWORD}@{Config.REDSHIFT_HOST}:{Config.REDSHIFT_PORT}/{Config.REDSHIFT_DB}"
