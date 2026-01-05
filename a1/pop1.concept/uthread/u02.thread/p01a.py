'''
example for with Thread
'''

import _thread
import time

count=0

def show(start=0, stop=0, step=1, threadName=None):
    global count
    for i in range(start, stop + 1, step):
        time.sleep(2)
        print(f"\nThread name: {threadName} = {i}", end="")
        count += 1

_thread.start_new_thread(show, (10, 50, 10, "th1",))
_thread.start_new_thread(show, (100, 500, 100, "th2",))
_thread.start_new_thread(show, (1000, 5000, 1000, "th3",))

while count != 15:
    pass

'''
output:

Thread name: th1 = 10
Thread name: th2 = 100
Thread name: th3 = 1000

Thread name: th2 = 200
Thread name: th1 = 20
Thread name: th3 = 2000

Thread name: th2 = 300
Thread name: th1 = 30
Thread name: th3 = 3000

Thread name: th2 = 400
Thread name: th3 = 4000
Thread name: th1 = 40

Thread name: th3 = 5000
Thread name: th2 = 500
Thread name: th1 = 50

'''
