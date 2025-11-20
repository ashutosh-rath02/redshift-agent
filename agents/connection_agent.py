from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

class ConnectionAgent:
    def __init__(self):
        self.engine = None

    def connect(self):
        """Establishes connection to Redshift."""
        print("🤖 Agent 1 (Connection): Attempting to connect to Redshift...")
        try:
            db_url = Config.get_db_url()
            if "None" in db_url:
                raise ValueError("Missing Redshift credentials in .env file.")
            
            self.engine = create_engine(db_url)
            # Test connection
            with self.engine.connect() as connection:
                result = connection.execute(text("SELECT 1"))
                print("✅ Agent 1: Connection successful!")
            return self.engine
        except Exception as e:
            print(f"❌ Agent 1: Connection failed. Error: {e}")
            return None
