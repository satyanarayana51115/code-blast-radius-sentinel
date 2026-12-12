def get_db_connection():
    return {"status": "connected", "pool_size": 10}

def execute_query(query: str):
    conn = get_db_connection()
    return f"Executed [{query}] on {conn}"