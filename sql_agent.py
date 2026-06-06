import sqlite3
from anthropic import Anthropic
from dotenv import load_dotenv
import os
load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

client = Anthropic(api_key=ANTHROPIC_API_KEY)

DB_PATH = "shop.db"

def get_schema():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    schemas = cursor.fetchall()
    conn.close()
    return "\n".join([s[0] for s in schemas])

def run_query(query: str):

    # Safety check
    query_upper = query.strip().upper()
    if not query_upper.startswith("SELECT"):
        return "Error: Only SELECT queries are allowed."
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return results
    except sqlite3.Error as e:
        return f"Database error: {str(e)}"

tools_definition = [
    {
        "name": "run_query",
        "description": "Run a SELECT SQL query against the shop database and return results. Only SELECT queries are allowed.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The SQL SELECT query to execute"
                }
            },
            "required": ["query"]
        }
    }
]

def run_agent(user_question: str):
    schema = get_schema()
    messages = [{"role": "user", "content": user_question}]
    try:
        while True:
            response = client.messages.create(
                model="claude-opus-4-5",
                max_tokens=1024,
                tools=tools_definition,
                system=f"You are a SQL expert. Use the run_query tool to answer questions about the database.\n\nDatabase schema:\n{schema}",
                messages=messages
            )
            
            messages.append({"role": "assistant", "content": response.content})
            
            if response.stop_reason == "tool_use":
                for block in response.content:
                    if block.type == "tool_use":
                        tool_name = block.name
                        tool_input = block.input
                        print(f"\n>>> Claude is calling: {tool_name}({tool_input})")
                        
                        if tool_name == "run_query":
                            result = run_query(tool_input["query"])
                        
                        messages.append({
                            "role": "user",
                            "content": [{
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": str(result)
                            }]
                        })
            else:
                for block in response.content:
                    if hasattr(block, "text"):
                        return block.text
    except anthropic.APIConnectionError:
        return "Error: Could not connect to Claude API. Check your internet connection."
    except anthropic.AuthenticationError:
        return "Error: Invalid API key. Check your .env file."
    except anthropic.RateLimitError:
        return "Error: API rate limit hit. Please wait and try again."