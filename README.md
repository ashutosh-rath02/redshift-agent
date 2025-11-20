# Redshift Multi-Agent System

This project implements a multi-agent system to interact with a Redshift database. It automates the process of connecting, discovering schemas, profiling data, and answering natural language queries.

## Features
-   **Connection Agent**: Securely connects to your Redshift cluster.
-   **Discovery Agent**: Automatically finds all public tables.
-   **Schema Agent**: Extracts column names and data types.
-   **Profiling Agent**: Fetches sample data and uses an LLM (Google Gemini) to generate semantic descriptions of your tables and columns.
-   **QA Agent**: Allows you to ask questions in plain English (e.g., "How many users signed up last week?") and gets the answer by generating and executing SQL.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure Environment**:
    -   Copy `.env.example` to `.env`.
    -   Fill in your Redshift credentials and Google API Key.
    ```
    REDSHIFT_HOST=...
    REDSHIFT_PORT=5439
    REDSHIFT_DB=...
    REDSHIFT_USER=...
    REDSHIFT_PASSWORD=...
    GOOGLE_API_KEY=...
    ```

## Usage

Run the main script:
```bash
python main.py
```

The system will:
1.  Connect to the DB.
2.  Scan for tables and profile them (this may take a moment the first time).
3.  Save a `database_documentation.json` file.
4.  Enter a chat loop where you can ask questions.

## Requirements
-   Python 3.8+
-   Access to a Redshift Cluster
-   Google Gemini API Key (or modify code to use OpenAI)

Built with <3 by Antigravity