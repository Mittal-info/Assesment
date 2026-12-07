import re
from .pricing import RATES


class BookingRejected(Exception):
    """Raised when a booking breaks a clinic business rule."""


def valid_phone(text):
    return bool(re.fullmatch(r"[6-9][0-9]{9}", str(text)))


def check_booking_rules(type_no, qty, home_visit=False):
    if type_no not in RATES:
        raise BookingRejected("Unknown treatment type.")
    maximum = RATES[type_no]["max_sessions"]
    if not isinstance(qty, int) or qty < 1 or qty > maximum:
        type_names = {1: "pain relief", 2: "sports rehab", 3: "post-surgery"}
        raise BookingRejected(f"Quantity must be 1 to {maximum} for {type_names[type_no]}.")
    if home_visit and type_no != 3:
        raise BookingRejected("Home visits are only for post-surgery rehab.")
    return True
