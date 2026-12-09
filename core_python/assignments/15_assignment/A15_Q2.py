# 2. Create a class Product with members as pid,pname,price and quantity .Add following methods:  

#    d. Constructor (Support both parameterized and parameterless)  
#    e. Destructor   
#    f. Show_product


class Product:
    def __init__(self, pid=None, pname=None, price=None, quantity=None):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

    def __del__(self):
        print(f'Product with ID {self.pid} is being deleted.')

    def show_product(self):
        print(f'Product ID: {self.pid}')
        print(f'Product Name: {self.pname}')
        print(f'Price: {self.price}')
        print(f'Quantity: {self.quantity}')
        
prod1 = Product(pid = 201, pname = "Analog Watch", price = 349, quantity = 10)
prod2 = Product(pid = 202, pname = "Digital Watch", price = 599, quantity = 20)

prod1.show_product()
print('++++'*20)
prod2.show_product()
print('++++'*20)