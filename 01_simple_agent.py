"""
Simple SQL Agent Dem# Initialize the Language Model
# GoogleGenerativeAI: Creates a Google Gemini model instance for the agent
# Parameters:
#   - model: Specifies which Gemini model to use (gemini-pro is the main model)
#   - temperature: Controls randomness (0 = deterministic, 1 = more creative)
llm = GoogleGenerativeAI(model="gemini-pro", temperature=0)s script demonstrates the basic usage of LangChain's SQL agent capabilities.
It creates a simple agent that can execute SQL queries against a SQLite database
without any safety restrictions.

Key Components:
- ChatOpenAI: The language model that powers the agent
- SQLDatabase: Wrapper for database connection and operations
- SQLDatabaseToolkit: Pre-built tools for SQL operations
- create_sql_agent: Factory function to create a SQL-capable agent

Safety Note: This agent has NO restrictions and can execute any SQL including
DELETE, DROP, INSERT, etc. It's meant for demonstration purposes only.
"""

# Import necessary LangChain components for SQL agent functionality
from langchain_google_genai import GoogleGenerativeAI  # Gemini model integration
from langchain_community.utilities import SQLDatabase  # Database connection wrapper
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from dotenv import load_dotenv; load_dotenv()  # Load environment variables from .env file

# Initialize the Language Model
# GoogleGenerativeAI: Creates a Google Gemini model instance for the agent
# Parameters:
#   - model: Specifies which Gemini model to use (gemini-pro is the main model)
#   - temperature: Controls randomness (0 = deterministic, 1 = more creative)
llm = GoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

# Create Database Connection
# SQLDatabase.from_uri: Creates a database wrapper from a connection string
# Parameters:
#   - uri: SQLite database file path (creates file if it doesn't exist)
# Returns: SQLDatabase object that handles connection management and query execution
db = SQLDatabase.from_uri("sqlite:///sql_agent_class.db")

# Create SQL Agent
# create_sql_agent: Factory function that creates a complete SQL-capable agent
# Parameters:
#   - llm: The language model instance to use for reasoning
#   - toolkit: SQLDatabaseToolkit provides pre-built tools for SQL operations
#     - db: Database connection object
#     - llm: Language model for query generation and result interpretation
#   - agent_type: Specifies the agent architecture ("zero-shot-react-description" for non-OpenAI models)
#   - verbose: If True, prints detailed execution steps for debugging
# Returns: AgentExecutor that can process natural language requests and execute SQL
agent = create_sql_agent(
    llm=llm,
    toolkit=SQLDatabaseToolkit(db=db, llm=llm),
    agent_type="zero-shot-react-description",
    verbose=True
)

# Execute Query Based on User Input
# Get user input for the query
print("\nSQL Agent ready! Ask me anything about the database.")
print("Example questions:")
print("- Show me the total number of customers by region")
print("- What are the top 3 customers by order value?")
print("- How many orders were placed in the last month?")
print("\nEnter your question (or 'quit' to exit):")

while True:
    user_input = input("> ").strip()
    
    if user_input.lower() in ['quit', 'exit', 'q']:
        print("Goodbye!")
        break
    
    if not user_input:
        print("Please enter a question or 'quit' to exit.")
        continue
        
    try:
        # Execute the query and get response
        response = agent.invoke({"input": user_input})
        print("\nResponse:", response["output"])
    except Exception as e:
        print(f"\nError: {str(e)}")
    
    print("\nEnter another question (or 'quit' to exit):")