"""
TOPIC COVERED:
- Custom Module: Designed for exporting and reusing functions across files.
- Functions with Type Hints
"""

def apply_coupon(total_amount: float, coupon_code: str) -> float:
    """Calculates and returns the discounted amount based on the coupon code."""
    coupon = coupon_code.upper().strip()
    
    if coupon == "SAVE10":
        return total_amount * 0.90  # 10% discount
    elif coupon == "FLAT50" and total_amount >= 200:
        return total_amount - 50.0  # Flat 50 discount
    return total_amount