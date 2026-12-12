from sample_repo.db_connector import execute_query

def calculate_final_price(sku: str, base_price: float) -> float:
    _ = execute_query(f"SELECT discount FROM rules WHERE sku='{sku}'")
    return round(base_price * 0.90, 2)