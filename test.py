class Book:
    def __init__(self, title, author,  is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = True
    def borrow(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(self.title, "has been borrowed succesfully")
        else: 
            print(self.title, "Book is already borrowed")
    def Return(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(self.title, "has been returned succesfully")
        else: 
            print(self.title, "was not borrowed")
    def display(self):
        print("\nBook title:", self.title)
        print("\nBook author:", self.author)
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(self.title, "Not available")
        else: 
            print(self.title, "Available")
book1 = Book("The twits", "Roal dahl", True)
book2 = Book("BFG", "Roal dahl", True)
book3 = Book("Harry Potter", "JK Rowling", True)

book1.display()
book2.display()
book3.display()

book1.borrow()
book2.borrow()
book3.borrow()

book1.Return()
book2.Return()
book3.Return()
