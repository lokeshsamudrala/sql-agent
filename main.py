from sql_agent import run_agent

if __name__ == "__main__":
    
    query = input()
    print(f"Answer: {run_agent(query)}")