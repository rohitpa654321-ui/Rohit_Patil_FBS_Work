import threading
import queue

q = queue.PriorityQueue()

q.put((3, "Low priority"))
q.put((1, "High priority"))
q.put((2, "Medium priority"))

while not q.empty():
    print(q.get())
    print("Queue size:", q.qsize())

print(q.full())
