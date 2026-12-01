from pricing_engine import calculate_final_price


def process_order(cart_total: float, promo_discount: float) -> dict:
    """Process customer checkout using the core pricing engine."""
    payable_amount = calculate_final_price(cart_total, promo_discount)
    return {
        "status": "confirmed",
        "total_payable": payable_amount,
    
