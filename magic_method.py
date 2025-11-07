#magic methods= Dunder methods(double underscore) __init__,__str__,__eq__
#they are automatically called by many of pythons builtin operations
#they allow developer to define or customize the behavior of objects

class Book:
    def __init__(self,title,auther,num_pages):
        self.title=title
        self.auther=auther
        self.num_pages=num_pages
    def __str__(self):
        return f"{self.title} by {self.auther} has {self.num_pages} pages"
    def __eq__(self,other):
        return self.title == other.title and self.auther == other.auther
    def __lt__(self, other):
        return self.num_pages < other.num_pages
    def __add__(self, other):
        return self.num_pages + other.num_pages
    def __contains__(self, item):
        return item in self.title or item in self.auther
    def __getitem__(self, item):
        if item=="title":
            return self.title
        if item=='auther':
            return self.auther
        if item=='num_pages':
            return self.num_pages
        else:
            return f"key {item} was not found"

book1=Book("the life","fen",60)
book2=Book("the life","fen",50)
book3=Book("the life habbit","fenu",40)
print(book1)
