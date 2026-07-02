import os
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

def initialize_bi_copilot():
    print("Initializing Agentic Orchestration Pipeline...\n")
    load_dotenv()
    
    # Connect to the local SQLite database created by setup_db.py
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(current_dir, '..', 'database', 'enterprise.db')
    db = SQLDatabase.from_uri(f"sqlite:///{db_path}")
    
    # Ensure you have an OPENAI_API_KEY in your .env file
    if not os.getenv("OPENAI_API_KEY"):
        print("MOCK MODE: No OpenAI API Key found. Simulating Copilot output...")
        return None, None

    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    # Create the specialized SQL agent
    agent_executor = create_sql_agent(
        llm, 
        db=db, 
        agent_type="openai-tools", 
        verbose=True
    )
    return agent_executor, db

if __name__ == "__main__":
    agent, db = initialize_bi_copilot()
    
    query = "What is the total Q4 revenue across all regions, and what was the top product in the East?"
    print(f"USER QUERY: {query}\n")
    
    if agent:
        print("AGENT EXECUTING WORKFLOW (Translating -> Querying -> Summarizing)...\n")
        response = agent.invoke({"input": query})
        print(f"\nFINAL BUSINESS SUMMARY:\n{response['output']}")
    else:
        print("FINAL BUSINESS SUMMARY (Simulated):")
        print("Based on the database, the total Q4 revenue across all regions is $1,920,000. The top performing product in the East region was the Data Analytics Platform.")