# Dead Lock : if two threads are waiting for each other to release the lock, they will never be able to proceed.
# This is called a deadlock.

import threading
from concurrent.futures import ThreadPoolExecutor
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def task1():
    with lock1:
        print("Thread 1: Lock 1 acquired")
        time.sleep(1)
        with lock2:
            print("Task 1")

def task2():
    with lock2:
        print("Thread 2: Lock 2 acquired")
        time.sleep(1)
        with lock1:
            print("Task 2")


            
with ThreadPoolExecutor(max_workers=3) as executor:
    executor.submit(task1)
    executor.submit(task2)
    
