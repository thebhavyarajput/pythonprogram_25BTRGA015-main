from abc import ABC, abstractmethod


class LibraryItem(ABC):
    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self.__is_issued = False

    def is_issued(self):
        return self.__is_issued

    def _set_issued(self, status):
        self.__is_issued = bool(status)

    @abstractmethod
    def get_summary(self):
        pass


class Book(LibraryItem):
    def __init__(self, book_id, title, author, category="General"):
        super().__init__(book_id, title)
        self.author = author
        self.category = category
        self.issued_to = None

    def mark_issued(self, member_id):
        if self.is_issued():
            raise ValueError(f"Book '{self.title}' is already issued.")
        self._set_issued(True)
        self.issued_to = member_id

    def mark_returned(self):
        if not self.is_issued():
            raise ValueError(f"Book '{self.title}' is not currently issued.")
        self._set_issued(False)
        self.issued_to = None

    def get_summary(self):
        status = f"Issued to {self.issued_to}" if self.is_issued() else "Available"
        return (
            f"[{self.item_id}] '{self.title}' by {self.author} "
            f"({self.category}) - {status}"
        )


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def max_books_allowed(self):
        return 3


class StudentMember(Member):
    def __init__(self, member_id, name, semester):
        super().__init__(member_id, name)
        self.semester = semester

    def max_books_allowed(self):
        return 4


class Library:
    def __init__(self, library_name):
        self.library_name = library_name
        self.books = {}
        self.members = {}

    def add_book(self, book):
        if book.item_id in self.books:
            raise ValueError(f"Book ID '{book.item_id}' already exists.")
        self.books[book.item_id] = book
        print(f"Added book: {book.title} ({book.item_id})")

    def register_member(self, member):
        if member.member_id in self.members:
            raise ValueError(f"Member ID '{member.member_id}' already exists.")
        self.members[member.member_id] = member
        print(f"Registered member: {member.name} ({member.member_id})")

    def display_catalog(self):
        if not self.books:
            print("Library catalog is empty.")
            return
        print(f"\n--- {self.library_name} Catalog ---")
        for book in self.books.values():
            print("  " + book.get_summary())

    def search_books(self, keyword="", category=""):
        keyword_low = keyword.lower()
        category_low = category.lower()
        results = [
            b
            for b in self.books.values()
            if (not keyword_low or keyword_low in b.title.lower() or keyword_low in b.author.lower())
            and (not category_low or category_low == b.category.lower())
        ]
        if not results:
            print("No matching books found.")
        else:
            print(f"\nFound {len(results)} book(s):")
            for book in results:
                print("  " + book.get_summary())

    def issue_book(self, book_id, member_id):
        if book_id not in self.books:
            raise KeyError(f"Book ID '{book_id}' not found.")
        if member_id not in self.members:
            raise KeyError(f"Member ID '{member_id}' not found.")

        book = self.books[book_id]
        member = self.members[member_id]

        if len(member.borrowed_books) >= member.max_books_allowed():
            raise ValueError(f"{member.name} has reached the borrowing limit.")

        book.mark_issued(member_id)
        member.borrowed_books.append(book_id)
        print(f"Issued '{book.title}' to {member.name} ({member_id}).")

    def return_book(self, book_id):
        if book_id not in self.books:
            raise KeyError(f"Book ID '{book_id}' not found.")
        book = self.books[book_id]
        holder_id = book.issued_to
        book.mark_returned()
        if holder_id and holder_id in self.members:
            if book_id in self.members[holder_id].borrowed_books:
                self.members[holder_id].borrowed_books.remove(book_id)
        print(f"Returned '{book.title}' successfully.")


campus_library = Library("Central Engineering Library")

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Register Student Member")
    print("3. Display All Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Search Books")
    print("7. Exit")

    choice = input("Select an option (1-7): ").strip()

    try:
        if choice == "1":
            b_id = input("Enter Book ID: ").strip().upper()
            title = input("Enter Book Title: ").strip().title()
            author = input("Enter Author Name: ").strip().title()
            cat = input("Enter Category (blank for General): ").strip().title()
            new_book = Book(b_id, title, author, cat if cat else "General")
            campus_library.add_book(new_book)

        elif choice == "2":
            m_id = input("Enter Member ID: ").strip().upper()
            m_name = input("Enter Student Name: ").strip().title()
            sem = int(input("Enter Semester: "))
            campus_library.register_member(StudentMember(m_id, m_name, sem))

        elif choice == "3":
            campus_library.display_catalog()

        elif choice == "4":
            b_id = input("Enter Book ID to issue: ").strip().upper()
            m_id = input("Enter Member ID: ").strip().upper()
            campus_library.issue_book(b_id, m_id)

        elif choice == "5":
            b_id = input("Enter Book ID to return: ").strip().upper()
            campus_library.return_book(b_id)

        elif choice == "6":
            kw = input("Enter title or author keyword (optional): ").strip()
            cat = input("Enter category filter (optional): ").strip()
            campus_library.search_books(kw, cat)

        elif choice == "7":
            print("Exiting Library Management System.")
            break

        else:
            print("Invalid option. Select 1 to 7.")

    except (ValueError, KeyError) as err:
        print(f"Library Error: {err}")
