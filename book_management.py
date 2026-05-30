from book import Book

class Book_Management:
  books = []
  def add_book(self, name, pages):
    self.books.append(Book(name, pages))

  def mark_book(self, num):
    self.books[num-1].borrow()

  def view_book(self):
    print("-----Books-----")
    for i, book in enumerate(self.books, start=1):
      print(f"{i}. {book.get_book()}")

  def remove_book(self, num):
    self.books.pop(num - 1)