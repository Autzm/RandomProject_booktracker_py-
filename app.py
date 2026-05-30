from book_management import Book_Management
from book import Book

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
