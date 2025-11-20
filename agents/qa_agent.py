import google.generativeai as genai
import pandas as pd
import json
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

class QAAgent:
    def __init__(self, engine, documentation):
        self.engine = engine
        self.documentation = documentation
        self.api_key = Config.GOOGLE_API_KEY
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None

    def ask(self, question):
        """Answers a natural language question about the data."""
        print(f"\n🤖 Agent 5 (QA): Processing question: '{question}'")
        
        if self.model is None:
            return "❌ Cannot answer question: No LLM API Key provided."

        # Step 1: Generate SQL
        sql_query = self._generate_sql(question)
        if not sql_query:
            return "❌ Could not generate SQL query."
        
        print(f"   -> Generated SQL: {sql_query}")

        # Step 2: Execute SQL
        try:
            df = pd.read_sql(sql_query, self.engine)
            print(f"   -> Query executed. Rows returned: {len(df)}")
        except Exception as e:
            return f"❌ SQL Execution failed: {e}"

        # Step 3: Synthesize Answer
        answer = self._synthesize_answer(question, sql_query, df)
        return answer

    def _generate_sql(self, question):
        """Generates SQL query from question and documentation."""
        # Create a context string from the documentation
        context_str = json.dumps(self.documentation, indent=2)
        
        prompt = f"""
        You are a Redshift SQL Expert.
        
        Database Context (JSON format with table descriptions and schemas):
        {context_str}
        
        User Question: {question}
        
        Task: Write a valid Redshift SQL query to answer the question.
        - Return ONLY the SQL query.
        - Do not include markdown formatting (```sql).
        - Use the public schema if not specified.
        """
        
        try:
            response = self.model.generate_content(prompt)
            sql = response.text.strip()
            # Clean up if the model still added markdown
            if sql.startswith("```"):
                sql = sql.replace("```sql", "").replace("```", "").strip()
            return sql
        except Exception as e:
            print(f"   -> Error generating SQL: {e}")
            return None

    def _synthesize_answer(self, question, sql, df):
        """Synthesizes a natural language answer from the data."""
        data_str = df.to_markdown(index=False)
        if len(data_str) > 5000: # Truncate if too large
            data_str = data_str[:5000] + "\n...(truncated)"
            
        prompt = f"""
        User Question: {question}
        SQL Query Used: {sql}
        
        Data Result:
        {data_str}
        
        Task: Answer the user's question based on the data result. Be concise and helpful.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error synthesizing answer: {e}"
