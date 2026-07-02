# Agentic BI Copilot 🤖💼

## Overview
The Agentic BI Copilot is an AI-powered enterprise application designed to democratize data access. It allows executives and non-technical staff to query complex business databases using plain English, entirely bypassing the need for manual SQL generation.

## Advanced Methodology
* **Agentic Orchestration:** Utilized LangChain to create a specialized SQL Agent capable of autonomous reasoning. The agent translates English to SQL, identifies table schemas, recovers from query errors autonomously, and synthesizes the returned data into human-readable summaries.
* **Secure Data Pipelines:** Engineered the prompt architecture to ensure read-only access to the underlying SQLite database, maintaining data integrity during AI interactions.
* **LLM Integration:** Leveraged OpenAI's function-calling capabilities (`openai-tools`) to strictly bind the agent to database retrieval tasks, minimizing hallucinations.

## Tech Stack
* **Generative AI:** LangChain, OpenAI API
* **Data Layer:** SQLite, SQLAlchemy
* **Languages:** Python, SQL

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Provision the mock database: `python src/setup_db.py`
3. *(Optional)* Add your `OPENAI_API_KEY` to a `.env` file in the root directory.
4. Execute the natural language workflow: `python src/agent_workflow.py`