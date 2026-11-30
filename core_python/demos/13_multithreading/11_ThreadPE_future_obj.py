

from concurrent.futures import ThreadPoolExecutor
import time

def task():
    time.sleep(2)
    return "Task completed"

with ThreadPoolExecutor(max_workers=2) as executor:

    future = executor.submit(task)

    print(future.done())

    result = future.result()

    print(result)
    print(future.done())