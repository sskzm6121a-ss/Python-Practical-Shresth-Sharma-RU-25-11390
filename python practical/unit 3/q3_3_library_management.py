# Unit: 3
# Question Number: 3.3

import datetime


class LibraryError(Exception):
    pass


class InvalidISBNError(LibraryError):
    pass


class BookNotFoundError(LibraryError):
    pass


class MemberNotFoundError(LibraryError):
    pass


class BookUnavailableError(LibraryError):
    pass


class BorrowLimitError(LibraryError):
    pass


class OutstandingFineError(LibraryError):
    pass


class Book:
    def __init__(self, isbn, title, author, copies=1):
        if not Book.is_valid_isbn(isbn):
            raise InvalidISBNError(f"'{isbn}' is not a valid ISBN-10 or ISBN-13.")
        if copies < 1:
            raise ValueError("A book needs at least one copy.")
        self.isbn = Book.clean_isbn(isbn)
        self.title = title
        self.author = author
        self.total_copies = copies
        self.available_copies = copies

    @staticmethod
    def clean_isbn(isbn):
        return str(isbn).replace("-", "").replace(" ", "").upper()

    @staticmethod
    def is_valid_isbn(isbn):
        code = Book.clean_isbn(isbn)
        if len(code) == 10:
            if not (code[:9].isdigit() and (code[9].isdigit() or code[9] == "X")):
                return False
            total = 0
            for position, char in enumerate(code, start=1):
                value = 10 if char == "X" else int(char)
                total += value * (11 - position)
            return total % 11 == 0
        if len(code) == 13 and code.isdigit():
            total = sum(int(ch) * (1 if index % 2 == 0 else 3) for index, ch in enumerate(code[:12]))
            return (10 - total % 10) % 10 == int(code[12])
        return False

    @property
    def is_available(self):
        return self.available_copies > 0

    def status(self):
        return "Available" if self.is_available else "All copies issued"

    def __str__(self):
        return (f"{self.isbn:<14}{self.title[:30]:<31}{self.author[:20]:<21}"
                f"{self.available_copies}/{self.total_copies}  {self.status()}")


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}
        self.fine_balance = 0.0
        self.history = []

    def can_borrow(self):
        return len(self.borrowed) < Member.MAX_BOOKS

    def add_borrowed(self, isbn, issue_date, due_date):
        self.borrowed[isbn] = (issue_date, due_date)
        self.history.append(("ISSUED", isbn, issue_date))

    def remove_borrowed(self, isbn, return_date):
        issue_date, due_date = self.borrowed.pop(isbn)
        self.history.append(("RETURNED", isbn, return_date))
        return issue_date, due_date

    def __str__(self):
        return (f"{self.member_id:<8}{self.name:<18}books: {len(self.borrowed)}/{Member.MAX_BOOKS}"
                f"   fine: Rs.{self.fine_balance:.2f}")


class Library:
    default_loan_days = 14
    fine_per_day = 5.0

    def __init__(self, name):
        self.name = name
        self.catalog = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days < 1:
            raise ValueError("Loan period must be at least 1 day.")
        cls.default_loan_days = days

    def _record(self, action, detail):
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log.append(f"{stamp} | {action:<10} | {detail}")

    def add_book(self, isbn, title, author, copies=1):
        code = Book.clean_isbn(isbn)
        if code in self.catalog:
            self.catalog[code].total_copies += copies
            self.catalog[code].available_copies += copies
            self._record("RESTOCK", f"{code} +{copies} copies")
            return self.catalog[code]
        book = Book(isbn, title, author, copies)
        self.catalog[book.isbn] = book
        self._record("ADD BOOK", f"{book.isbn} {book.title}")
        return book

    def register_member(self, member_id, name):
        if member_id in self.members:
            raise LibraryError(f"Member id {member_id} already exists.")
        member = Member(member_id, name)
        self.members[member_id] = member
        self._record("REGISTER", f"{member_id} {name}")
        return member

    def get_book(self, isbn):
        code = Book.clean_isbn(isbn)
        if code not in self.catalog:
            raise BookNotFoundError(f"No book with ISBN {code} in the catalog.")
        return self.catalog[code]

    def get_member(self, member_id):
        if member_id not in self.members:
            raise MemberNotFoundError(f"No member with id {member_id}.")
        return self.members[member_id]

    def issue_book(self, isbn, member_id, issue_date=None):
        book = self.get_book(isbn)
        member = self.get_member(member_id)
        if member.fine_balance > 0:
            raise OutstandingFineError(f"{member.name} must clear a fine of Rs.{member.fine_balance:.2f} first.")
        if not member.can_borrow():
            raise BorrowLimitError(f"{member.name} already holds {Member.MAX_BOOKS} books.")
        if book.isbn in member.borrowed:
            raise LibraryError(f"{member.name} already has '{book.title}'.")
        if not book.is_available:
            raise BookUnavailableError(f"'{book.title}' has no available copies.")
        issue_date = issue_date or datetime.date.today()
        due_date = issue_date + datetime.timedelta(days=Library.default_loan_days)
        book.available_copies -= 1
        member.add_borrowed(book.isbn, issue_date, due_date)
        self._record("ISSUE", f"{book.isbn} -> {member.member_id}, due {due_date}")
        return due_date

    def return_book(self, isbn, member_id, return_date=None):
        book = self.get_book(isbn)
        member = self.get_member(member_id)
        if book.isbn not in member.borrowed:
            raise LibraryError(f"{member.name} has not borrowed '{book.title}'.")
        return_date = return_date or datetime.date.today()
        issue_date, due_date = member.remove_borrowed(book.isbn, return_date)
        book.available_copies += 1
        late_days = max((return_date - due_date).days, 0)
        fine = late_days * Library.fine_per_day
        member.fine_balance += fine
        self._record("RETURN", f"{book.isbn} <- {member.member_id}, late {late_days} days, fine Rs.{fine:.2f}")
        return late_days, fine

    def pay_fine(self, member_id, amount):
        member = self.get_member(member_id)
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        paid = min(amount, member.fine_balance)
        member.fine_balance -= paid
        self._record("FINE PAID", f"{member_id} Rs.{paid:.2f}")
        return paid

    def search(self, keyword):
        keyword = keyword.lower().strip()
        return [b for b in self.catalog.values() if keyword in b.title.lower() or keyword in b.author.lower()]


def read_int(prompt, default=None):
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            return default
        try:
            return int(raw)
        except ValueError:
            print("  Please enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number.")


def load_sample_data(library):
    sample_books = [
        ("9780134685991", "Effective Java", "Joshua Bloch", 2),
        ("9780132350884", "Clean Code", "Robert C. Martin", 1),
        ("9780596517748", "JavaScript: The Good Parts", "Douglas Crockford", 2),
        ("9780262033848", "Introduction to Algorithms", "Thomas H. Cormen", 1),
        ("9781491946008", "Fluent Python", "Luciano Ramalho", 1),
        ("9780201616224", "The Pragmatic Programmer", "Andrew Hunt", 2),
    ]
    for isbn, title, author, copies in sample_books:
        library.add_book(isbn, title, author, copies)
    library.register_member(1, "Asha Verma")
    library.register_member(2, "Ravi Kumar")
    library.register_member(3, "Neha Iyer")
    library.log.clear()


def print_books(books):
    if not books:
        print("  No books found.")
        return
    print(f"{'ISBN':<14}{'Title':<31}{'Author':<21}Copies  Status")
    print("-" * 90)
    for book in books:
        print(book)


def main():
    library = Library("City Central Library")
    load_sample_data(library)
    print(f"Welcome to {library.name}  (sample catalog and members loaded)")

    while True:
        print("\n========== LIBRARY MENU ==========")
        print(" 1. Add book         2. Register member   3. Issue book")
        print(" 4. Return book      5. Search books      6. Show catalog")
        print(" 7. Member details   8. Pay fine          9. Transaction log")
        print("10. Change default loan days             0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                isbn = input("ISBN: ")
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                copies = read_int("Copies (default 1): ", 1)
                library.add_book(isbn, title, author, copies)
                print("  Book saved.")
            elif choice == "2":
                member_id = read_int("New member id: ")
                library.register_member(member_id, input("Name: ").strip())
                print("  Member registered.")
            elif choice == "3":
                isbn = input("ISBN: ")
                member_id = read_int("Member id: ")
                due = library.issue_book(isbn, member_id)
                print(f"  Issued successfully. Due date: {due}")
            elif choice == "4":
                isbn = input("ISBN: ")
                member_id = read_int("Member id: ")
                kept = read_int("Days the book was kept (blank = returned today): ", -1)
                return_date = None
                if kept >= 0:
                    member = library.get_member(member_id)
                    issue_date = member.borrowed.get(Book.clean_isbn(isbn), (datetime.date.today(),))[0]
                    return_date = issue_date + datetime.timedelta(days=kept)
                late, fine = library.return_book(isbn, member_id, return_date)
                print(f"  Returned. Late by {late} day(s). Fine added: Rs.{fine:.2f}")
            elif choice == "5":
                print_books(library.search(input("Search title or author: ")))
            elif choice == "6":
                print_books(library.catalog.values())
            elif choice == "7":
                member = library.get_member(read_int("Member id: "))
                print(" ", member)
                for isbn, (issued, due) in member.borrowed.items():
                    print(f"    {isbn}  {library.catalog[isbn].title:<30} issued {issued}  due {due}")
            elif choice == "8":
                member_id = read_int("Member id: ")
                paid = library.pay_fine(member_id, read_float("Amount: "))
                print(f"  Rs.{paid:.2f} received. Remaining fine: Rs.{library.get_member(member_id).fine_balance:.2f}")
            elif choice == "9":
                if not library.log:
                    print("  No transactions yet.")
                for entry in library.log:
                    print(" ", entry)
            elif choice == "10":
                Library.set_default_loan_days(read_int("New loan period in days: "))
                print(f"  Default loan period is now {Library.default_loan_days} days.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("  Invalid choice.")
        except LibraryError as error:
            print(f"  Library error: {error}")
        except ValueError as error:
            print(f"  Invalid input: {error}")


if __name__ == "__main__":
    main()
