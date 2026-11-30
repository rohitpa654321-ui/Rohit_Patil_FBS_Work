### Multithreading

import threading
import time
def worker(num):
    print(f"Worker {num} : Start")
    time.sleep(2)
    print(f"Worker {num} : End")
    
print("Main : Start")

t1 = threading.Thread(target=worker, args = (1,))
t2 = threading.Thread(target=worker, args = (2,))

print("Main : Starting Thread")

t1.start()
t2.start()

print("Main : Waiting")

t1.join()
t2.join()

print("Main : End")