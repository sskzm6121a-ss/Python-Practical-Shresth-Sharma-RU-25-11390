# Unit: 2
# Question Number: 2.1 (helper module)

import math

GST_RATE = 0.18


def format_currency(amount):
    return f"Rs. {amount:,.2f}"


def tiered_discount_rate(subtotal):
    """Tiered discount: bigger bills get a bigger discount."""
    if subtotal >= 10000:
        return 0.10
    if subtotal >= 5000:
        return 0.07
    if subtotal >= 2000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return round(amount * rate, 2)


def round_up_to_rupee(amount):
    return math.ceil(amount)


def print_line(width=64, char="-"):
    print(char * width)
