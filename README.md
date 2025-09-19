# SQL Agent with Google Gemini

A collection of Python scripts demonstrating the implementation of an AI-powered SQL agent using Google's Gemini API and LangChain. This project showcases different levels of SQL query execution, from simple LLM interactions to complex, guardrailed database operations.

## Project Structure

```
├── scripts/
│   ├── 00_simple_llm.py        # Basic LLM interaction demo
│   ├── 01_simple_agent.py      # Simple SQL agent implementation
│   ├── 02_risky_delete_demo.py # Demonstrates unsafe SQL operations
│   ├── 03_guardrailed_agent.py # SQL agent with safety measures
│   ├── 04_complex_queries.py   # Advanced SQL query handling
│   ├── reset_db.py            # Database reset utility
│   └── sql_agent_seed.sql     # Initial database schema and data
```

## Prerequisites

- Python 3.11+
- Google Gemini API key
- SQLite3

## Installation

1. Create a virtual environment:
```bash
python -m venv pracagent
source pracagent/bin/activate  # On Linux/Mac
# or
.\pracagent\Scripts\activate  # On Windows
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Set up your Google Gemini API key:
```bash
export GOOGLE_API_KEY='your-api-key-here'
```

## Usage

Each script demonstrates different aspects of the SQL agent:

### 1. Simple LLM (00_simple_llm.py)
Basic demonstration of LLM interaction with the Google Gemini model.

### 2. Simple Agent (01_simple_agent.py)
Implementation of a basic SQL agent that can execute queries without safety measures.

### 3. Risky Delete Demo (02_risky_delete_demo.py)
Shows potential risks of unguarded SQL operations and why safety measures are important.

### 4. Guardrailed Agent (03_guardrailed_agent.py)
Enhanced version with security measures to prevent dangerous operations.

### 5. Complex Queries (04_complex_queries.py)
Advanced implementation handling complex SQL queries with comprehensive safety checks.

## Features

- Integration with Google's Gemini API
- Interactive query input
- SQL query validation and safety checks
- Support for complex date-based queries
- Prevention of dangerous operations (DELETE, DROP, etc.)
- Database state preservation
- Comprehensive error handling

## Security Features

The project implements several security measures:
- Prevention of write operations (INSERT, UPDATE, DELETE)
- Multiple statement execution prevention
- SQL injection protection
- Whitelisting of SELECT statements only
- Special handling for date functions and other SQL features

## Database

The project uses SQLite with a sample database that can be reset using `reset_db.py`. The schema and initial data are provided in `sql_agent_seed.sql`.

## Example Queries

```sql
-- Simple query
SELECT * FROM customers LIMIT 5;

-- Complex date-based query
SELECT COUNT(*) FROM orders WHERE order_date >= date('now', '-1 month');

-- Analytical query
SELECT c.customer_name, COUNT(o.order_id) as order_count 
FROM customers c 
JOIN orders o ON c.customer_id = o.customer_id 
GROUP BY c.customer_name;
```

## Error Handling

The system provides clear error messages for:
- Invalid SQL syntax
- Unauthorized operations
- Multiple statement attempts
- Malformed date functions
- General SQL execution errors

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Google Gemini API
- LangChain framework
- SQLite database
