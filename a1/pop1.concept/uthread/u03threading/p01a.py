'''
example for with Thread
'''

import threading
import time

def show(start=0, stop=0, step=1, threadName=None):
    for i in range(start, stop + 1, step):
        time.sleep(2)
        print(f"\nThread name: {threadName} = {i}", end="")

th1=threading.Thread(target=show, args=(10, 50, 10, "th1",), name="th1")
th2=threading. Thread(target=show, args=(100, 500, 100, "th2",), name="th2")
th3=threading. Thread(target=show, args=(1000, 5000, 1000, "th3",), name="th3")

th1.start()
th2.start()
th3.start()

'''
output:


Thread name: th2 = 100
Thread name: th1 = 10
Thread name: th3 = 1000

Thread name: th2 = 200
Thread name: th1 = 20
Thread name: th3 = 2000

Thread name: th2 = 300
Thread name: th1 = 30
Thread name: th3 = 3000

Thread name: th2 = 400
Thread name: th1 = 40
Thread name: th3 = 4000

Thread name: th2 = 500
Thread name: th1 = 50
Thread name: th3 = 5000

'''
