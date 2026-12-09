# 3.  Create a class Shirt with members as sid,sname,type(formal etc), price and
#     size(small,large etc) .Add following methods:

#     g. Constructor (Support both parameterized and parameterless)
#     h. Destructor
#     i. ShowBook


class Shirt:
    def __init__(self, sid=None, sname=None, type=None, price=None, size=None):
        self.sid = sid
        self.sname = sname
        self.type = type
        self.price = price
        self.size = size

    def __del__(self):
        print(f'Shirt with ID {self.sid} is being deleted.')

    def showShirt(self):
        
        print(f'Shirt ID: {self.sid}')
        print(f'Shirt Name: {self.sname}')
        print(f'Type: {self.type}')
        print(f'Price: {self.price}')
        print(f'Size: {self.size}')
        
shirt1 = Shirt (sid = 'f01', sname = "Formal Shirt", type = "Formal", price = 651, size = "Large")
shirt3 = Shirt (sid = 'f02', sname = "Formal AppleCutter", type = "Formal", price = 549, size = "Large")
shirt2 = Shirt(sid = 'c01', sname = "Casual Shirt", type = "Casual", price = 499, size = "Large")

shirt1.showShirt()
print('++++'*20)
shirt2.showShirt()
print('++++'*20)
shirt3.showShirt()
print('++++'*20)

shirt1.__del__()

shirt1.showShirt()
print('++++'*20)
del shirt1
print('++++'*20)
# shirt1.showShirt()