def calculate_final_price(base_price: float, discount_rate: float) -> float:
    """Calculate the discounted item price."""
    if base_price < 0:
        raise ValueError("Base price cannot be negative")
    return round(base_price * (1 - discount_rate), 2)
