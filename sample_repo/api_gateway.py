from sample_repo.order_processor import create_order

def handle_checkout_request(payload: dict) -> dict:
    return create_order(
        token=payload["token"],
        sku=payload["sku"],
        base_price=payload["base_price"],
    )