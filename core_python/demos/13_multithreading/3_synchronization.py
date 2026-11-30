
from threading import Thread,Lock
from time import sleep

class Withdrw(Thread):
    bal=100
    lock=Lock()
    
    # def run(self):
    def withdraw(self):
        
        Withdrw.lock.acquire()
        
        if Withdrw.bal>0:
            print(self.name,"Chek Baalance")
            Withdrw.bal=Withdrw.bal-50
            print(self.name,"Balance get Withdrow")
            sleep(1)
            # custom name for thread
            self.name="Thread-"+str(self.ident)
            print(self.name)
            
        else:
            print("Insuficent fund ")
        print(f"Remening amount={Withdrw.bal}")
        
        Withdrw.lock.release()
    
    def run(self):
        self.withdraw()

t1=Withdrw()
t2=Withdrw()
t3=Withdrw()
t1.start()
t2.start()
t3.start()