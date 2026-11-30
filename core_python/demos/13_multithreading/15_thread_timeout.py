### thread timeout : A timeout prevents a thread from waiting indefinitely for a particular operation.

import threading
import time

def task():
    print("Worker started")
    time.sleep(5)
    print("Worker completed")

t = threading.Thread(target= task)

t.start()

t.join(timeout=2)

print("Main thread continues")

if t.is_alive():
    print("Timeout! Worker is still running")