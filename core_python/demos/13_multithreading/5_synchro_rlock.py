### Synchronization using RLock

# RLock (Reentrant Lock) allows a thread to acquire the same lock multiple times.

import threading

lock = threading.RLock()

def function1():
    with lock:
        print("Function 1 started")
        function2()

def function2():
    with lock:
        print("Function 2 started")

t1 = threading.Thread(target=function1)

t1.start()
t1.join()