### Synchronization with the condition 

# A Condition internally uses a lock to coordinate threads.

import threading
import time

condition = threading.Condition()

def consumer():
    with condition:
        print("Consumer: Waiting for data")

        condition.wait()

        print("Consumer: Data received")

def producer():
    time.sleep(2)

    with condition:
        print("Producer: Data is ready")

        condition.notify()

t1 = threading.Thread(target=consumer)
t2 = threading.Thread(target=producer)

t1.start()
t2.start()

t1.join()
t2.join()