'''
example for without Thread
'''

def show(start=0, stop=0, step=1, taskName=None):
    for i in range(start, stop + 1, step):
        print(f"\nThread name: {taskName} = {i}", end="")

show(10, 50, 10, "tk1")
show(100, 500, 100, "tk2")
show(1000, 5000, 1000, "tk3")

'''
output:
Thread name: tk1 = 10
Thread name: tk1 = 20
Thread name: tk1 = 30
Thread name: tk1 = 40
Thread name: tk1 = 50

Thread name: tk2 = 100
Thread name: tk2 = 200
Thread name: tk2 = 300
Thread name: tk2 = 400
Thread name: tk2 = 500

Thread name: tk3 = 1000
Thread name: tk3 = 2000
Thread name: tk3 = 3000
Thread name: tk3 = 4000
Thread name: tk3 = 5000

'''
