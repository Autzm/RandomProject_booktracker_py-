# Book Management System

A simple book management application built with Python.

## Features

- Add new books
- View all books
- Mark books as borrowed
- Remove books from the collection
- Simple menu-driven interface

## How to Use

1. Select an option from the menu
2. Add books by entering a title and page count
3. View your current book collection
4. Mark books as borrowed when needed
5. Remove books you no longer want to track
6. Exit the program when finished

## Menu Options

```text
1. Add book
2. Mark book
3. View book
4. Remove book
5. Quit
```

## Example

```text
-----Books-----
1. Python Basics...[250]
2. Linux Essentials...[400]-----------[Borrowed]
3. Docker Guide...[180]
```

## Run the Program
docker build -t booktracker .

docker run -it --rm booktracker

## Concepts Practiced

- Classes and Objects
- Encapsulation
- Lists
- Methods
- Loops
- Functions
- User Input Handling
- Basic Object-Oriented Programming (OOP)