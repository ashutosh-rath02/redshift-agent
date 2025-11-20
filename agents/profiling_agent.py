import pandas as pd
import google.generativeai as genai
import os
import json
import sys

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

class ProfilingAgent:
    def __init__(self, engine):
        self.engine = engine
        self.api_key = Config.GOOGLE_API_KEY
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None
            print("⚠️ Agent 4: No Google API Key found. Profiling will be limited to basic stats.")

    def fetch_sample_data(self, table, limit=100):
        """Fetches sample data from the table."""
        try:
            query = f"SELECT * FROM {table} LIMIT {limit}"
            df = pd.read_sql(query, self.engine)
            return df
        except Exception as e:
            print(f"   -> Error fetching data for {table}: {e}")
            return pd.DataFrame()

    def generate_description(self, table_name, columns, sample_df):
        """Generates a description for the table and its columns using LLM."""
        if self.model is None:
            return "Description unavailable (No LLM API Key)."

        # Prepare context for LLM
        # We will send a summary of the dataframe to the LLM
        data_summary = sample_df.head(5).to_markdown(index=False)
        col_info = ", ".join([f"{c['name']} ({c['type']})" for c in columns])
        
        prompt = f"""
        You are a Data Analyst. Analyze the following Redshift table.
        
        Table Name: {table_name}
        Columns: {col_info}
        
        Sample Data (first 5 rows):
        {data_summary}
        
        Task:
        1. Provide a brief description of what this table likely represents.
        2. For each column, provide a short description of what the data represents and its format.
        
        Format the output as JSON:
        {{
            "table_description": "...",
            "columns": {{
                "column_name": "description and format"
            }}
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Extract JSON from response (handling potential markdown code blocks)
            text = response.text
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            return json.loads(text)
        except Exception as e:
            print(f"   -> Error generating description for {table_name}: {e}")
            return {"table_description": "Error generating description", "columns": {}}

    def profile_database(self, schema_info):
        """Profiles the entire database based on schema info."""
        print("🤖 Agent 4 (Profiling): Profiling tables and columns...")
        full_documentation = {}
        
        for table, columns in schema_info.items():
            print(f"   -> Profiling table: {table}")
            sample_df = self.fetch_sample_data(table)
            
            if not sample_df.empty:
                description_json = self.generate_description(table, columns, sample_df)
                full_documentation[table] = {
                    "schema": columns,
                    "profiling": description_json
                }
            else:
                full_documentation[table] = {
                    "schema": columns,
                    "profiling": "No data available to profile."
                }
                
        print("✅ Agent 4: Profiling complete.")
        return full_documentation
