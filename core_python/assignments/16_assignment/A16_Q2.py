# 2. Create a class Product with members as pid,pname,price and quantity .
#    Add following methods:

#    e. Constructor (Support both parameterized and parameterless)
#    f. Destructor
#    g. Show_product
#    h. Add static member discount.
#    i. Provide methods for applying discount on price of product.


import math

class Product:
    discount = 0.15

    def __init__(self, pid=None, pname=None, price=None, quantity=None):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

    def __del__(self):
        print(f'Product with ID {self.pid} is deleted.')

    def show_product(self):
        print(f'Product ID: {self.pid}')
        print(f'Product Name: {self.pname}')
        print(f'Price: {self.price}')
        print(f'Quantity: {self.quantity}')

    def apply_discount(self):
        discounted_price = self.price * (1 - Product.discount)
        return round(discounted_price, 2) 
    
    
prod1 = Product(pid='p01', pname="Spectacle", price=1599, quantity=5)
prod2 = Product(pid='p02', pname="Headphones", price=1200, quantity=10)

prod1.show_product()
print('++++'*20)
prod2.show_product()
print('++++'*20)
print(f'Discounted Price for Spectacle: {prod1.apply_discount()}')
print(f'Discounted Price for Headphones: {prod2.apply_discount()}')