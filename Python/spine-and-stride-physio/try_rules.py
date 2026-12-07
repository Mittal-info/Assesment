from rules.pricing import amount
from rules.checks import check_booking_rules, BookingRejected

# (test label, type number, quantity, home visit)
bookings = [
    ("T1", 1, 4, False),
    ("T2", 2, 6, False),
    ("T3", 3, 3, True),
    ("T4", 1, 2, True),
]

with open("rules_log.txt", "a", encoding="utf-8") as log_file:
    for label, type_no, qty, home_visit in bookings:
        try:
            check_booking_rules(type_no, qty, home_visit)
            result = f"{label}: Rs. {amount(type_no, qty, home_visit):,.2f}"
        except BookingRejected as error:
            result = f"{label}: Rejected: {error}"
        print(result)
        log_file.write(result + "\n")
