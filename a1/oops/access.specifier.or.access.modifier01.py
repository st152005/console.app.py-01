i=100

class Test:
    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
        return

    def show(self):
        print("show (x): ",self.x)
        print("show (_y): ",self._y)
        print("show (__z): ",self.__z)

obj=Test()
obj.show()
print("obj.x:",obj.x)
print("obj._y:",obj._y)
print("obj.__z:",obj.__z)


'''
output:
show (x):  10
show (_y):  20
show (__z):  30
obj.x: 10
obj._y: 20

AttributeError: 'Test' object has no attribute '__z'
'''
