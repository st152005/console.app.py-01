'''
example for thread with daemon feature
'''

import threading
import time

def taskA():
    print("Started: Task-A")
    time.sleep(2)
    print("Stopped: Task-A")

def taskB():
    print("Started: Task-B")
    print("Stopped: Task-B")

th1=threading. Thread(target=taskA, daemon=True)
th2=threading. Thread(target=taskB)

th1.start()
th2.start()

th1.join()
th2.join()

'''
output:

Started: Task-A
Started: Task-B
Stopped: Task-B
Stopped: Task-A
'''
