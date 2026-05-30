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