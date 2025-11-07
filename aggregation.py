#both class can live without one another but they have relationship
class Library:
    def __init__(self,name):
        self.name=name
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def print_books(self):
        return [f"{book.title} by {book.auther} " for book in self.books ]

class Book:
    def __init__(self,title,auther):
        self.title=title
        self.auther=auther
library=Library("AAit")

book1=Book("what is life","fenet")
book2=Book("life","fen")
book3=Book("who are you","f")
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(library.print_books())

