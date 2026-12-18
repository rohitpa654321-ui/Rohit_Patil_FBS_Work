# 1. Create a class Book with members as bid,bname,price and author.Add following methods:  

#       a. Constructor (Support both parameterized and parameterless)  
#       b. Destructor   
#       c. ShowBook  
#       d. Add static variable count and also maintain count of objects created.


class Book:
    count = 0  # Static Varible

    def __init__(self, bid=None, bname=None, price=None, author=None):
        self.bid = bid
        self.bname = bname
        self.price = price
        self.author = author
        Book.count += 1  # Increment count when a new object is created

    def __del__(self):
        print(f'Book with ID {self.bid} is being deleted.')
        Book.count -= 1  # Decrement count when an object is deleted

    def showBook(self):
        print(f'Book ID: {self.bid}')
        print(f'Book Name: {self.bname}')
        print(f'Price: {self.price}')
        print(f'Author: {self.author}')
        
book1 = Book(bid='bk01', bname="Ramayana", price=499, author="Rushi Valmiki")
book2 = Book(bid='bk02', bname="Grantha Sahithya", price=501, author="Rushi Valmiki")
book3 = Book(bid='bk03', bname="Mahabharata", price=701, author="Rushi Vedavyasa")

book1.showBook()
print('++++'*20)
book2.showBook()
print('++++'*20)
book3.showBook()
print('++++'*20)

print(f'Total Count Books created: {Book.count}')
print('++++'*20)