from sqlalchemy import inspect

class DiscoveryAgent:
    def __init__(self, engine):
        self.engine = engine

    def discover_tables(self, schema="public"):
        """Discovers tables in the specified schema."""
        print(f"🤖 Agent 2 (Discovery): Looking for tables in '{schema}' schema...")
        try:
            inspector = inspect(self.engine)
            tables = inspector.get_table_names(schema=schema)
            print(f"✅ Agent 2: Found {len(tables)} tables: {tables}")
            return tables
        except Exception as e:
            print(f"❌ Agent 2: Failed to discover tables. Error: {e}")
            return []
