# Redshift Multi-Agent System Implementation Plan

## Objective
Build a multi-agent system to interact with a Redshift database, discover schema, profile data, and answer natural language queries.

## Architecture
The system will be composed of 5 distinct agents (modules):

1.  **Connection Agent**: Handles database connection and session management.
2.  **Discovery Agent**: Identifies public tables in the database.
3.  **Schema Agent**: Extracts column names and types for the discovered tables.
4.  **Profiling Agent**: Fetches sample data (e.g., 100 rows) and generates a descriptive document/context for each column. (Requires LLM for semantic understanding).
5.  **Q&A Agent**: Takes natural language input, uses the generated context to write SQL, executes it, and returns the result.

## Tech Stack
-   **Language**: Python
-   **Database Driver**: `psycopg2-binary` or `sqlalchemy`
-   **Data Handling**: `pandas`
-   **LLM Integration**: `google-generativeai` (Gemini) or `openai` (User to provide key). I will implement a generic interface.
-   **Environment**: `.env` for credentials.

## File Structure
```
redshift_multi_agent/
├── .env.example
├── requirements.txt
├── main.py
├── config.py
└── agents/
    ├── __init__.py
    ├── base_agent.py
    ├── connection_agent.py
    ├── discovery_agent.py
    ├── schema_agent.py
    ├── profiling_agent.py
    └── qa_agent.py
```

## Step-by-Step Implementation

### 1. Setup
-   Create project directory.
-   Create `requirements.txt` and install dependencies.
-   Create `config.py` to load environment variables.

### 2. Agents Implementation
-   **ConnectionAgent**:
    -   Inputs: Credentials.
    -   Outputs: Active Connection/Engine.
-   **DiscoveryAgent**:
    -   Inputs: Connection.
    -   Outputs: List of table names (public schema).
-   **SchemaAgent**:
    -   Inputs: Connection, Table List.
    -   Outputs: Dictionary of `{table: {column: type}}`.
-   **ProfilingAgent**:
    -   Inputs: Connection, Schema Info.
    -   Actions: Fetch `SELECT * FROM table LIMIT 100`.
    -   Processing: Use LLM to summarize what the column represents based on name + sample data.
    -   Outputs: Rich Metadata Document (JSON/Markdown).
-   **QAAgent**:
    -   Inputs: User Query, Rich Metadata Document.
    -   Actions: LLM generates SQL -> Execute SQL -> LLM summarizes answer.
    -   Outputs: Final Answer.

### 3. Orchestration
-   `main.py` will run the pipeline sequentially.
-   First run: Generate the Metadata Document (can be cached).
-   Loop: Accept user questions.

## Notes
-   I will use a placeholder or a mock for the LLM if an API key is not provided, but the code will be ready for a real API key (Gemini/OpenAI).
-   I will assume standard Redshift connection parameters (Host, Port, DB, User, Pass).
