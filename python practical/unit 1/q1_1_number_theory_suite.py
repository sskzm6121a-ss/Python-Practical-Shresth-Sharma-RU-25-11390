# Unit: 1
# Question Number: 1.1


def get_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors = []
    d = 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors


def option_prime():
    n = get_int("Enter a number (>= 2): ", 2)
    print(f"  {n} is {'a prime' if is_prime(n) else 'NOT a prime'} number.")
    print(f"  Prime factors of {n}: {prime_factors(n)}")


def option_armstrong_palindrome():
    n = get_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    if total == n:
        print(f"  {n} is an Armstrong number.")
    else:
        print(f"  {n} is NOT an Armstrong number (digit-power sum = {total}).")
    if digits == digits[::-1]:
        print(f"  {n} is a Palindrome.")
    else:
        print(f"  {n} is NOT a Palindrome.")


def option_gcd_lcm():
    a = get_int("Enter first number (>= 1): ", 1)
    b = get_int("Enter second number (>= 1): ", 1)
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = get_int("Enter number of rows (1-15): ", 1)
    if rows > 15:
        print("  Too large, using 15 rows.")
        rows = 15
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def option_future():
    pass


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime check & prime factors")
        print("2. Armstrong & Palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice, try again.")
            continue

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            option_future()
            print("  Option 5 is not implemented yet.")


if __name__ == "__main__":
    main()
