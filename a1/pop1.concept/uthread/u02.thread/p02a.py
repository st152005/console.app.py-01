import threading
import time

def show():
    for x in range(1, 6, 1):
        time.sleep(1)
        print(f"\nshow x {x}", end="")

def display():
    for y in range(11, 66, 11):
        time.sleep(1)
        print(f"\ndisplay y {y}", end="")

obj1=threading. Thread(target=show)
obj2=threading. Thread(target=display)

obj1.start()
obj2.start()

'''
output:

show x 1
display y 11

display y 22
show x 2

display y 33
show x 3

display y 44
show x 4

display y 55
show x 5
'''
