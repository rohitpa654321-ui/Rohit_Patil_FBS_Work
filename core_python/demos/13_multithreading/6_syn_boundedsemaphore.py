### synchronization with semaphore

import threading
import time

semaphore = threading.Semaphore(2)
bound = threading.BoundedSemaphore(2)

def task(n):
    with bound:
        print("Thread", n, "entered")
        time.sleep(2)
        print("Thread", n, "exited")

threads = []

for i in range(1, 7):
    t = threading.Thread(target=task, args=(i,))
    threads.append(t)
    t.start()
    
for t in threads:
    t.join()
    

