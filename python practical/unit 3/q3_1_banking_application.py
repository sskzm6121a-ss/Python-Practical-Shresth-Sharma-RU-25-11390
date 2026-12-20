# Unit: 3
# Question Number: 3.1

import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 3.5

    def __init__(self, account_number, holder, opening_balance=0.0, overdraft_limit=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number
        self.holder = holder
        self.__balance = float(opening_balance)
        self.overdraft_limit = float(overdraft_limit)
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount, note=""):
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append((stamp, kind, amount, self.__balance, note))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < -self.overdraft_limit:
            raise ValueError(f"Overdraft protection: insufficient funds (limit {self.overdraft_limit}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER-OUT", amount, f"to {other.account_number}")
        other._log("TRANSFER-IN", amount, f"from {self.account_number}")

    def add_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 100 / 12, 2)
        if interest > 0:
            self.__balance += interest
            self._log("INTEREST", interest)
        return interest

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and 8 <= len(number) <= 12

    def statement(self):
        print(f"\nStatement for {self.holder} ({self.account_number})")
        print(f"{'Time':<21}{'Type':<14}{'Amount':>10}{'Balance':>12}  Note")
        for t, k, a, b, n in self.transactions:
            print(f"{t:<21}{k:<14}{a:>10.2f}{b:>12.2f}  {n}")

    def __str__(self):
        return f"{self.account_number} | {self.holder:<12} | Balance: {self.__balance:,.2f}"


accounts = {}


def get_account(prompt):
    number = input(prompt).strip()
    acc = accounts.get(number)
    if acc is None:
        print("  Account not found.")
    return acc


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number.")


def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1 Create account   2 Deposit   3 Withdraw   4 Transfer")
        print("5 Statement        6 List all  7 Change interest rate   8 Add monthly interest   0 Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                num = input("Account number (8-12 digits): ").strip()
                if num in accounts:
                    print("  Account already exists.")
                    continue
                name = input("Holder name: ").strip()
                opening = read_amount("Opening balance: ")
                od = read_amount("Overdraft limit (0 for none): ")
                accounts[num] = BankAccount(num, name, opening, od)
                print("  Account created.")
            elif choice in ("2", "3", "5", "8"):
                acc = get_account("Account number: ")
                if acc is None:
                    continue
                if choice == "2":
                    acc.deposit(read_amount("Amount: "))
                    print("  Deposited. New balance:", acc.balance)
                elif choice == "3":
                    acc.withdraw(read_amount("Amount: "))
                    print("  Withdrawn. New balance:", acc.balance)
                elif choice == "5":
                    acc.statement()
                else:
                    print("  Interest credited:", acc.add_interest())
            elif choice == "4":
                src = get_account("From account: ")
                dst = get_account("To account: ")
                if src and dst:
                    src.transfer(dst, read_amount("Amount: "))
                    print("  Transfer successful.")
            elif choice == "6":
                for acc in accounts.values():
                    print(" ", acc)
                print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif choice == "7":
                BankAccount.update_interest_rate(read_amount("New rate (%): "))
                print("  Rate updated to", BankAccount.interest_rate)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
