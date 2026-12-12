from sample_repo.auth_service import verify_user_token
from sample_repo.pricing_engine import calculate_final_price

def create_order(token: str, sku: str, base_price: float) -> dict:
    if not verify_user_token(token):
        raise PermissionError("Invalid user token")
    final_amount = calculate_final_price(sku, base_price)
    return {"sku": sku, "charged": final_amount, "status": "CONFIRMED"}