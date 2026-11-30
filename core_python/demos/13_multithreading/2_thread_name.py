
import threading

def task():
    pass

t1 = threading.Thread(target=task , name="Data-Progressing")  # this is used to set the name of thread

# if name is not provided then default name is given to thread as "Thread-1" , "Thread-2" and so on

t1.name = "Data-Processing"   # this is used to set the name of thread if we want to change

print(t1.name)
