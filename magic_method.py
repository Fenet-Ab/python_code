#magic methods= Dunder methods(double underscore) __init__,__str__,__eq__
#they are automatically called by many of pythons builtin operations
#they allow developer to define or customize the behavior of objects

class Book:
    def __init__(self,title,auther,num_pages):
        self.title=title
        self.auther=auther
        self.num_pages=num_pages
book1=Book("the life mistry","fenet",60)
book2=Book("the life","fen",50)
book3=Book("the life habbit","fenu",40)
