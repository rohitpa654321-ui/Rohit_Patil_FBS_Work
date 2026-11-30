from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def task(n):
    time.sleep(n)
    return f"Task {n} completed"

with ThreadPoolExecutor(max_workers=3) as executor:

    futures = [
        executor.submit(task, n)
        for n in [3, 1, 2]
    ]

    for future in as_completed(futures):
        print(future.result())
        
        
### Shutdown() : stop accepting new tasks and manages executor shutdown 
        
executor.shutdown(
    wait=True,               # Wait for submitted tasks
    cancel_futures=True      # Cancels pending tasks
)

print(executor._shutdown)