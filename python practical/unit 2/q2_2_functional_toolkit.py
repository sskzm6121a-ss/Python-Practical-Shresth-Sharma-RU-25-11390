# Unit: 2
# Question Number: 2.2

from functools import reduce

operation_count = 0


def track_operation(label):
    global operation_count
    operation_count += 1
    return f"[op #{operation_count}] {label}"


def fibonacci(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_series(count):
    return [fibonacci(i) for i in range(count)]


def factorial(n):
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] < target:
        return binary_search(values, target, mid + 1, high)
    return binary_search(values, target, low, mid - 1)


def gcd_recursive(a, b):
    return a if b == 0 else gcd_recursive(b, a % b)


def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    if len(cleaned) < 2:
        return True
    if cleaned[0] != cleaned[-1]:
        return False
    return is_palindrome(cleaned[1:-1])


def flatten(nested):
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


def hanoi(disks, source, target, spare, moves):
    if disks == 0:
        return moves
    hanoi(disks - 1, source, spare, target, moves)
    moves.append(f"Move disk {disks} from {source} to {target}")
    hanoi(disks - 1, spare, target, source, moves)
    return moves


def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"


def describe_order(item, quantity=1, *extras, **options):
    parts = [f"{quantity} x {item}"]
    if extras:
        parts.append("extras=" + ", ".join(str(e) for e in extras))
    for key, value in sorted(options.items()):
        parts.append(f"{key}={value}")
    return " | ".join(parts)


def scope_demo():
    x = "local-x"
    results = [f"inside scope_demo(): x = {x}"]

    def inner():
        nonlocal x
        x = "modified-by-inner"
        return f"inside inner(): x = {x}"

    results.append(inner())
    results.append(f"back in scope_demo(): x = {x}")
    return results


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


def clean_negatives(values):
    return list(filter(lambda v: v >= 0, values))


def extract_evens(values):
    return list(filter(lambda v: v % 2 == 0, values))


def apply_discount(values, percent):
    return list(map(lambda v: round(v * (1 - percent / 100), 2), values))


def square_all(values):
    return list(map(lambda v: v ** 2, values))


def read_number_list(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            return [float(token) if "." in token else int(token) for token in raw]
        except ValueError:
            print("  Please enter numbers separated by spaces or commas.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")


def recursion_menu():
    while True:
        print("\n--- Recursive Functions ---")
        print("1. Fibonacci series")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Recursive GCD")
        print("6. Recursive palindrome check")
        print("7. Flatten nested list")
        print("8. Tower of Hanoi")
        print("0. Back")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                count = read_int("How many terms? ")
                print(track_operation("fibonacci"), fibonacci_series(count))
            elif choice == "2":
                n = read_int("Enter n: ")
                print(track_operation("factorial"), f"{n}! = {factorial(n)}")
            elif choice == "3":
                values = read_number_list("Enter numbers: ")
                print(track_operation("recursive_sum"), recursive_sum(values))
            elif choice == "4":
                values = sorted(read_number_list("Enter numbers: "))
                target = read_int("Search for: ")
                index = binary_search(values, target)
                print(track_operation("binary_search"), f"sorted list = {values}")
                print("  Found at index" if index != -1 else "  Not found", index if index != -1 else "")
            elif choice == "5":
                a, b = read_int("First number: "), read_int("Second number: ")
                print(track_operation("gcd_recursive"), gcd_recursive(a, b))
            elif choice == "6":
                text = input("Enter text: ")
                print(track_operation("is_palindrome"), "Palindrome" if is_palindrome(text) else "Not a palindrome")
            elif choice == "7":
                sample = [1, [2, [3, 4]], 5, [[6], 7]]
                print(track_operation("flatten"), f"{sample} -> {flatten(sample)}")
            elif choice == "8":
                disks = read_int("Number of disks (1-5): ")
                if not 1 <= disks <= 5:
                    print("  Choose between 1 and 5.")
                    continue
                moves = hanoi(disks, "A", "C", "B", [])
                print(track_operation("hanoi"), f"{len(moves)} moves")
                for step, move in enumerate(moves, 1):
                    print(f"  {step:>2}. {move}")
            elif choice == "0":
                return
            else:
                print("  Invalid choice.")
        except (ValueError, RecursionError) as error:
            print("  Error:", error)


def arguments_menu():
    print("\n--- Arguments and Scope ---")
    print(track_operation("default arguments"))
    print(" ", greet("Asha"))
    print(" ", greet("Asha", "Namaste"))
    print(" ", greet("Asha", punctuation="?"))
    print(track_operation("keyword arguments"))
    print(" ", greet(greeting="Hi", name="Ravi"))
    print(track_operation("*args and **kwargs"))
    print(" ", describe_order("Pizza"))
    print(" ", describe_order("Pizza", 2, "cheese", "olives", size="large", crust="thin"))
    print(track_operation("local vs global vs nonlocal"))
    for line in scope_demo():
        print(" ", line)
    counter = make_counter()
    print("  closure counter calls:", counter(), counter(), counter())
    print(f"  Global operation_count so far: {operation_count}")


def pipeline_menu():
    print("\n--- Functional Data Pipeline ---")
    values = read_number_list("Enter a list of numbers (can include negatives): ")
    if not values:
        print("  Empty list.")
        return
    cleaned = clean_negatives(values)
    evens = extract_evens(cleaned)
    discounted = apply_discount(cleaned, 10)
    squared = square_all(evens)
    total = reduce(lambda a, b: a + b, cleaned, 0)
    largest = reduce(lambda a, b: a if a > b else b, cleaned) if cleaned else None
    print(track_operation("filter/map/reduce pipeline"))
    print("  Original          :", values)
    print("  Negatives removed :", cleaned)
    print("  Even numbers      :", evens)
    print("  10% discounted    :", discounted)
    print("  Evens squared     :", squared)
    print("  Sum (reduce)      :", total)
    print("  Maximum (reduce)  :", largest)
    print("  Sorted by distance from 10:", sorted(cleaned, key=lambda v: abs(v - 10)))


def main():
    while True:
        print("\n========== FUNCTIONAL TOOLKIT ==========")
        print("1. Recursive functions")
        print("2. Arguments and scope")
        print("3. Lambda / filter / map data pipeline")
        print("4. Show total operations executed")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            recursion_menu()
        elif choice == "2":
            arguments_menu()
        elif choice == "3":
            pipeline_menu()
        elif choice == "4":
            print(f"  Total operations executed: {operation_count}")
        elif choice == "0":
            print(f"Goodbye! Operations executed: {operation_count}")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
