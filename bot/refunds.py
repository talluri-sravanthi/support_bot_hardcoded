from .config import DISCOUNT_RATE


def refund_amount(price: float, days_since_delivery: int, opened: bool) -> float:
    if days_since_delivery <= 7 and not opened:
        return price
    if days_since_delivery <= 7 and opened:
        return price * 0.85
    if days_since_delivery <= 10:
        return price * 0.70
    return 0.0


def discount(price: float, is_member: bool) -> float:
    if is_member and price > 20000:
        return price * 0.15
    if is_member:
        return price * DISCOUNT_RATE
    if price > 50000:
        return 2000.0
    return 0.0
