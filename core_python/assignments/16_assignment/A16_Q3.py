# 3. Create a class Shirt with members as sid,sname,type(formal etc), price and size(small,large etc).
#    Add following methods:  

#       j. Constructor (Support both parameterized and parameterless)  
#       k. Destructor   
#       l. ShowBook  
#       m. For each size of shirt price should change by 10%. 

#   (eg. If 1000 is price then small price = 1000, medium = 1100,large=1200 and 
#   xlarge=1300) Use static concept. 


class Shirt:
    
    discount = 0.10
    
    def __init__(self, sid=None, sname=None, type=None,base_price=None, size=None):
        self.sid = sid
        self.sname = sname
        self.type = type
        self.base_price = base_price
        self.size = size
        
    def __del__(self):
        print(f'Shirt with ID {self.sid} is being deleted.')
        
    
    @staticmethod
    def calculate_price(base_price, size):
        size_multiplier = {
            'small': 1.0,
            'medium': 1.1,
            'large': 1.2,
            'xlarge': 1.3
        }
        return  base_price * size_multiplier.get(size.lower())

        
    def showShirt(self):
        print(f'Shirt ID: {self.sid}')
        print(f'Shirt Name: {self.sname}')
        print(f'Type: {self.type}')
        print(f'Price: {self.calculate_price(self.base_price, self.size)}')
        print(f'Size: {self.size}')
        
        
            
    
shirt1 = Shirt(sid='f01', sname="Formal Shirt", type="Formal", base_price=651, size="Large")
shirt2 = Shirt(sid='c01', sname="Casual Shirt", type="Casual", base_price=499, size="Medium")

shirt1.showShirt()
print('++++'*20)
shirt2.showShirt()
print('++++'*20)
