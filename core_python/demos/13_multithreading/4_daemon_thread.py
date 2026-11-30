### Daemon thread is a thread that runs in the background 
# and does not prevent the program from exiting.
# When all non-daemon threads have completed, the program will exit, 
# even if daemon threads are still running.

import threading
import time

def background():
    while True:
        print("Background running...")
        time.sleep(1)

t1 = threading.Thread( target=background, daemon=True)

t1.start()

print("Main thread completed")