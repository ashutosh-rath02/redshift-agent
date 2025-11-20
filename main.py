import os
import json
from agents.connection_agent import ConnectionAgent
from agents.discovery_agent import DiscoveryAgent
from agents.schema_agent import SchemaAgent
from agents.profiling_agent import ProfilingAgent
from agents.qa_agent import QAAgent

def main():
    print("🚀 Starting Redshift Multi-Agent System...")
    
    # 1. Connection
    conn_agent = ConnectionAgent()
    engine = conn_agent.connect()
    
    if not engine:
        print("❌ System halted due to connection failure.")
        return

    # 2. Discovery
    discovery_agent = DiscoveryAgent(engine)
    tables = discovery_agent.discover_tables()
    
    if not tables:
        print("⚠️ No tables found or discovery failed.")
        # Proceeding might be useless, but let's see if we can do anything else or just exit
        return

    # 3. Schema Extraction
    schema_agent = SchemaAgent(engine)
    schema_info = schema_agent.get_schema_details(tables)

    # 4. Profiling & Documentation
    # Check if we have cached documentation to save time/cost
    doc_file = "database_documentation.json"
    if os.path.exists(doc_file):
        print("📂 Loading cached documentation...")
        with open(doc_file, "r") as f:
            documentation = json.load(f)
    else:
        profiling_agent = ProfilingAgent(engine)
        documentation = profiling_agent.profile_database(schema_info)
        # Save documentation
        with open(doc_file, "w") as f:
            json.dump(documentation, f, indent=4)
        print(f"💾 Documentation saved to {doc_file}")

    # 5. Q&A Loop
    qa_agent = QAAgent(engine, documentation)
    
    print("\n" + "="*50)
    print("💬 System Ready! Ask questions about your data.")
    print("Type 'exit' or 'quit' to stop.")
    print("="*50 + "\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break
            
        if not user_input.strip():
            continue
            
        answer = qa_agent.ask(user_input)
        print(f"Agent: {answer}\n")

if __name__ == "__main__":
    main()
