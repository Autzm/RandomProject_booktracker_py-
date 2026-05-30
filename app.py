
class Book:
  def __init__(self, name, pages):
    self.name = name
    self.pages = pages
    self.is_borrowed = False

  def borrow(self):
    self.is_borrowed = True

  def get_book(self):
    if self.is_borrowed == True:
      return f"{self.name}...[{self.pages}]-----------[Borrowed]"
    else:
      return f"{self.name}...[{self.pages}]"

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

def main():
  manager = Book_Management()

  while True:
    display()
    choice = int(input("Enter your choice: "))
    choice = validate_choice(choice, 1, 5)
    match choice:
      case 1:
        name = input("Enter the name of the book: ")
        pages = input("How many pages are there: ")
        manager.add_book(name, pages)
      case 2:
        print(manager.view_book())
        num = int(input("Which book do you want to mark: "))
        manager.mark_book(num)
      case 3:
        print(manager.view_book())
      case 4:
        print(manager.view_book())
        num = int(input("Which book do you want to remove: "))
        manager.remove_book(num)
      case 5:
        break

  print("Exited")




def display():
  print("1. Add book")
  print("2. Mark book")
  print("3. View book")
  print("4. Remove book")
  print("5. Quit")

def validate_choice(choice, min, max):
  while True:
    if choice >= min and choice <= max:
      break
    choice = int(input("Enter valid choice: "))
  return choice

if __name__ == "__main__":
  main()
