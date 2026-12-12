from sample_repo.db_connector import execute_query

def verify_user_token(token: str) -> bool:
    result = execute_query(f"SELECT * FROM tokens WHERE token='{token}'")
    return bool(result)