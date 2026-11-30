# Exception handling in threading


from concurrent.futures import ThreadPoolExecutor
import threading

# An exception raised inside a normal Thread does not automatically propagate to the thread that called start().    

def task():
    try:
        result = 10 / 0
        print(result)
    except Exception as e:
        print("Error:", e)

t = threading.Thread(target=task)

t.start()
t.join()


# With ThreadPoolExecutor, exceptions can be retrieved through Future.result():

def task():
    return 10 / 0

with ThreadPoolExecutor(max_workers=2) as executor:

    future = executor.submit(task)

    try:
        print(future.result())
    except Exception as e:
        print("Error:", e)