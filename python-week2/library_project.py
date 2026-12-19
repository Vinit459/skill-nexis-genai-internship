# Mini project - Library Management using OOP


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        print("Added:", title)

    def show_books(self):
        for book in self.books:
            status = "Available" if book.available else "Issued"
            print("-", book.title, "by", book.author, "|", status)

    def issue_book(self, title):
        for book in self.books:
            if book.title == title and book.available:
                book.available = False
                print("Issued:", title)
                return
        print("Book not available:", title)

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.available = True
                print("Returned:", title)
                return
        print("Book not found:", title)


if __name__ == "__main__":
    lib = Library()
    lib.add_book("Python Basics", "Guido")
    lib.add_book("Machine Learning", "Andrew")
    lib.add_book("Data Structures", "Narasimha")

    lib.show_books()
    lib.issue_book("Python Basics")
    lib.show_books()
    lib.return_book("Python Basics")
    lib.show_books()
