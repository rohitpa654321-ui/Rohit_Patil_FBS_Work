### ThreadPoolExecutor
# The use of `ThreadPoolExecutor` from the `concurrent.futures`

from concurrent.futures import ThreadPoolExecutor

def task(n):
    print("Task:", n)

with ThreadPoolExecutor(max_workers=3) as executor:
    for i in range(5):
        executor.submit(task, i)
        
print('\n\nNext example without using ThreadPoolExecutor\n\n')        
        
# Its used to manage a pool of threads, allowing you to submit tasks to be executed concurrently.
# simple code without using ThreadPoolExecutor

import threading

def task(n):
    print("Task:", n)

threads = []

for i in range(5):
    t = threading.Thread(target=task, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()