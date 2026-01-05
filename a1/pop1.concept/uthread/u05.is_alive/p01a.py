'''
example for is_alive method
'''

import threading
import time

count=0

def show(start=0, stop=0, step=1, threadName=None):
    global count
    for i in range(start, stop + 1, step):
        time.sleep (2)
        print(f"\nThread name: {threadName} = {i}", end="")
        count += 1

th1=threading.Thread(target=show, args=(10, 50, 10, "th1",), name="th1")
th2=threading.Thread(target=show, args=(100, 500, 100, "th2",), name="th2")
th3=threading. Thread(target=show, args=(1000, 5000, 1000, "th3",), name="th3")

th1.start()
th2.start()
th3.start()

while count != 15:
    time.sleep(2)
    print(f"\n{time.ctime()}:{th1.name} is alive {th1.is_alive()}", end="")
    print(f"\n{time.ctime()}:{th2.name} is alive {th2.is_alive()}", end="")
    print(f"\n{time.ctime()}:{th3.name} is alive {th3.is_alive()}", end="")

'''
output:

Thread name: th1 = 10
Sun Jan  4 17:40:38 2026:th1 is alive True
Thread name: th2 = 100
Thread name: th3 = 1000
Sun Jan  4 17:40:38 2026:th2 is alive True
Sun Jan  4 17:40:38 2026:th3 is alive True

Thread name: th1 = 20
Thread name: th2 = 200
Thread name: th3 = 2000
Sun Jan  4 17:40:40 2026:th1 is alive True
Sun Jan  4 17:40:40 2026:th2 is alive True
Sun Jan  4 17:40:40 2026:th3 is alive True

Thread name: th1 = 30
Thread name: th2 = 300
Thread name: th3 = 3000
Sun Jan  4 17:40:42 2026:th1 is alive True
Sun Jan  4 17:40:42 2026:th2 is alive True
Sun Jan  4 17:40:42 2026:th3 is alive True

Thread name: th2 = 400
Thread name: th1 = 40
Thread name: th3 = 4000
Sun Jan  4 17:40:44 2026:th1 is alive True
Sun Jan  4 17:40:44 2026:th2 is alive True
Sun Jan  4 17:40:44 2026:th3 is alive True

Thread name: th2 = 500
Thread name: th1 = 50
Thread name: th3 = 5000
Sun Jan  4 17:40:46 2026:th1 is alive True
Sun Jan  4 17:40:46 2026:th2 is alive False
Sun Jan  4 17:40:46 2026:th3 is alive False


'''
      
