class Drink:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
        print("Constructor: Drink")
        return

    def __del__(self):
        del self.x,self.y
        print("Destructor: Drink")
        return

    def show(self):
        print(f"x value: %.2f" %(self.x))
        print(f"y value: %.2f" %(self.y))
        return

dr1=Drink()

dr2=Drink(56.5,63)

dr1.show()
dr2.show()

del dr1
del dr2

'''
output:
Constructor: Drink
Constructor: Drink
x value: 0.00
y value: 0.00
x value: 56.50
y value: 63.00
Destructor: Drink
Destructor: Drink
'''
