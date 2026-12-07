# All prices are in Indian Rupees (INR).
RATES = {
    1: {"name": "Pain relief", "session_rate": 450, "max_sessions": 10},
    2: {"name": "Sports rehab", "session_rate": 600, "max_sessions": 12, "discount_from": 6, "discount_rate": 0.10},
    3: {"name": "Post-surgery", "first_session": 900, "other_sessions": 500, "max_sessions": 8},
}
HOME_VISIT_FEE_PER_SESSION = 250


def amount(type_no, qty, home_visit=False):
    """Return the final booking amount as a float, in rupees."""
    if type_no not in RATES:
        raise ValueError("Unknown treatment type.")
    if not isinstance(qty, int) or qty < 1:
        raise ValueError("Quantity must be at least 1.")

    rule = RATES[type_no]
    if type_no == 1:
        total = rule["session_rate"] * qty
    elif type_no == 2:
        total = rule["session_rate"] * qty
        if qty >= rule["discount_from"]:
            total -= total * rule["discount_rate"]
    else:
        total = rule["first_session"] + (qty - 1) * rule["other_sessions"]
        if home_visit:
            total += HOME_VISIT_FEE_PER_SESSION * qty
    return round(total, 2)
