# Unit: 2
# Question Number: 2.1

import datetime
import math

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 80, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 450.0, "stock": 40, "category": "Grocery"},
    "P202": {"name": "Olive Oil", "price": 650.0, "stock": 25, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1800.0, "stock": 15, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1500.0, "stock": 20, "category": "Electronics"},
}

PROMO_ITEMS = {"P102", "P202", "P302"}
PROMO_CATEGORIES = {"Grocery", "Beauty"}
PROMO_EXTRA_DISCOUNT = 0.05

cart = []


def show_inventory():
    bu.print_line()
    print(f"{'Code':<7}{'Name':<14}{'Category':<13}{'Price':>10}{'Stock':>8}")
    bu.print_line()
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<14}{item['category']:<13}{item['price']:>10.2f}{item['stock']:>8}")
    bu.print_line()


def add_to_cart():
    code = input("Enter product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        return
    if qty <= 0:
        print("  Quantity must be positive.")
        return
    if qty > inventory[code]["stock"]:
        print(f"  Only {inventory[code]['stock']} in stock.")
        return
    inventory[code]["stock"] -= qty
    for line in cart:
        if line["code"] == code:
            line["qty"] += qty
            break
    else:
        cart.append({"code": code, "qty": qty})
    print(f"  Added {qty} x {inventory[code]['name']}.")


def show_cart():
    if not cart:
        print("  Cart is empty.")
        return
    for line in cart:
        item = inventory[line["code"]]
        print(f"  {line['code']} {item['name']:<14} x{line['qty']:<4} = {bu.format_currency(item['price'] * line['qty'])}")


def checkout():
    if not cart:
        print("  Cart is empty, nothing to bill.")
        return
    subtotal = 0.0
    promo_total = 0.0
    purchased_codes = set()
    purchased_categories = set()

    for line in cart:
        item = inventory[line["code"]]
        amount = item["price"] * line["qty"]
        subtotal += amount
        purchased_codes.add(line["code"])
        purchased_categories.add(item["category"])

    promo_bought = purchased_codes & PROMO_ITEMS
    promo_missed = PROMO_ITEMS - purchased_codes
    promo_cat_hit = purchased_categories & PROMO_CATEGORIES
    all_categories = purchased_categories | PROMO_CATEGORIES

    for line in cart:
        if line["code"] in promo_bought:
            promo_total += inventory[line["code"]]["price"] * line["qty"]

    tier_rate = bu.tiered_discount_rate(subtotal)
    tier_discount = round(subtotal * tier_rate, 2)
    promo_discount = round(promo_total * PROMO_EXTRA_DISCOUNT, 2)
    taxable = subtotal - tier_discount - promo_discount
    gst = bu.calculate_gst(taxable)
    grand = taxable + gst
    payable = bu.round_up_to_rupee(grand)
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print()
    bu.print_line(64, "=")
    print(f"{'RETAIL INVOICE':^64}")
    print(f"Date/Time: {now}")
    bu.print_line(64, "=")
    print(f"{'Item':<16}{'Qty':>5}{'Rate':>12}{'Amount':>14}")
    bu.print_line()
    for line in cart:
        item = inventory[line["code"]]
        print(f"{item['name']:<16}{line['qty']:>5}{item['price']:>12.2f}{item['price'] * line['qty']:>14.2f}")
    bu.print_line()
    print(f"{'Subtotal':<40}{bu.format_currency(subtotal):>24}")
    print(f"{f'Tier discount ({tier_rate:.0%})':<40}{'- ' + bu.format_currency(tier_discount):>24}")
    print(f"{'Promo item discount (5%)':<40}{'- ' + bu.format_currency(promo_discount):>24}")
    print(f"{'GST (18%)':<40}{'+ ' + bu.format_currency(gst):>24}")
    print(f"{'Grand total (rounded up)':<40}{bu.format_currency(payable):>24}")
    bu.print_line(64, "=")
    print(f"Unique categories purchased : {sorted(purchased_categories)}")
    print(f"Promo categories matched    : {sorted(promo_cat_hit) or 'None'}")
    print(f"Categories (bought | promo) : {sorted(all_categories)}")
    print(f"Promo items bought          : {sorted(promo_bought) or 'None'}")
    print(f"Promo items you missed      : {sorted(promo_missed) or 'None'}")
    print(f"(math.ceil rounding applied: {math.ceil(grand) - grand:.2f} added)")
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. View cart  4. Checkout  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            show_cart()
        elif choice == "4":
            checkout()
        elif choice == "5":
            print("Thank you for shopping!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
