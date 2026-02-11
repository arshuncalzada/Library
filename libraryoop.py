class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            print("\nYou borrowed the book successfully.")
        else:
            print("\nSorry, the book is already borrowed (unavailable).")

    def return_book(self):
        if not self.available:
            self.available = True
            print("\nYou returned the book successfully.")
        else:
            print("\nThis book is already available. No need to return it.")

    def is_available(self):
        return self.available

    def display_info(self):
        status = "Available" if self.available else "Unavailable (Borrowed)"
        print("\n--- Book Information ---")
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publication Year:", self.year)
        print("Status:", status)


def main():
    print("=== Library Book Management System ===")

    title = input("Enter book title: ")
    author = input("Enter author name: ")

    while True:
        year_input = input("Enter publication year: ")
        if year_input.isdigit():
            year = int(year_input)
            break
        else:
            print("Please enter a valid year (numbers only).")

    book = Book(title, author, year)

    print("\nBook details saved!")
    book.display_info()

    while True:
        print("\n--- Menu ---")
        print("1 - Borrow book")
        print("2 - Return book")
        print("3 - Display book information")
        print("4 - Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book.borrow_book()
        elif choice == "2":
            book.return_book()
        elif choice == "3":
            book.display_info()
        elif choice == "4":
            print("\nThank you for using the Library Book Management System!")
            break
        else:
            print("\nInvalid choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
