# Bounded Queue - maxsize ( queue can hold only a limited number of items)
# also as Blocking Queue - if the queue is full, the producer will wait until there is space in the queue

import threading 
import queue

q = queue.Queue(maxsize=5)   

def producer():
    for i in range(1, 6):
        q.put(i)
        print("Produced:", i)
        time.sleep(1)
    print("Queue size:", q.qsize())
    print("Queue full:", q.full())

def consumer():
    while not q.empty():
        item = q.get()
        print("Consumed:", item)
        q.task_done()

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t1.join()

t2.start()
t2.join()

print("All tasks completed")