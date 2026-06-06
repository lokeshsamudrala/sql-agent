# SQL Agent

A simple AI-powered SQL agent that answers natural language questions about a database using Claude.

## What It Does

Ask questions in plain English, get answers from the database.

```
"Which city has the most customers?" → "New York with 2 customers"
"What is the total revenue?" → "Total revenue is $2,449.94"
```

## Tech Stack

- Python
- SQLite
- Anthropic Claude
- Claude Tool Use

## Project Structure

```
sql_agent/
├── create_db.py      # Creates the database
├── seed_db.py        # Populates with sample data
├── sql_agent.py      # Core agent logic
├── main.py           # Entry point
├── .env              # API keys (never commit)
├── .gitignore
└── requirements.txt
```

## Setup

1. Clone the repo
```bash
git clone <your-repo-url>
cd sql_agent
```

2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Add your API key
```bash
# Create .env file
ANTHROPIC_API_KEY=your_api_key_here
```

5. Set up the database
```bash
python create_db.py
python seed_db.py
```

6. Run the agent
```bash
python main.py
```

## How It Works

1. Agent fetches the database schema
2. Sends schema + user question to Claude
3. Claude writes a SQL query and calls the `run_query` tool
4. Agent executes the query against the database
5. Claude returns a human-readable answer

## Safety

- Only `SELECT` queries are allowed
- Destructive queries (`DROP`, `DELETE`, `UPDATE`) are blocked

## Example Input & Output

**Question 1:**
```
Question: Which city has the most customers?

>>> Claude is calling: run_query({'query': 'SELECT city, COUNT(*) as customer_count FROM customers GROUP BY city ORDER BY customer_count DESC LIMIT 1'})

Answer: New York has the most customers with 2 customers.
```

**Question 2:**
```
Question: What is the total revenue from all orders?

>>> Claude is calling: run_query({'query': 'SELECT SUM(p.price * o.quantity) as total_revenue FROM orders o JOIN products p ON o.product_id = p.id'})

Answer: The total revenue from all orders is $2,449.94.
```

**Question 3:**
```
Question: Which product has been ordered the most?

>>> Claude is calling: run_query({'query': 'SELECT p.name, SUM(o.quantity) as total_ordered FROM orders o JOIN products p ON o.product_id = p.id GROUP BY p.name ORDER BY total_ordered DESC LIMIT 1'})

Answer: Headphones has been ordered the most with a total of 3 units ordered.
```

**Safety Check:**
```
# Attempting a destructive query
run_query("DROP TABLE customers")

→ Error: Only SELECT queries are allowed.
```