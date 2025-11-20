from sqlalchemy import inspect

class SchemaAgent:
    def __init__(self, engine):
        self.engine = engine

    def get_schema_details(self, tables, schema="public"):
        """Fetches column details for the list of tables."""
        print("🤖 Agent 3 (Schema): Fetching column details...")
        schema_info = {}
        try:
            inspector = inspect(self.engine)
            for table in tables:
                columns = inspector.get_columns(table, schema=schema)
                # Simplify column info to name and type
                col_details = [{"name": col["name"], "type": str(col["type"])} for col in columns]
                # Sort columns by name
                col_details.sort(key=lambda x: x["name"])
                schema_info[table] = col_details
                print(f"   -> Processed schema for table: {table}")
            
            print("✅ Agent 3: Schema extraction complete.")
            return schema_info
        except Exception as e:
            print(f"❌ Agent 3: Failed to extract schema. Error: {e}")
            return {}
