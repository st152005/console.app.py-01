'''
Example for operator overloading for '+' arithmetic operator
'''
class Plus:
    def __init__(self, x):
        self.x=x
    def __add__(self, other):
        return Plus(self.x + other.x)

obja=Plus (2)
print("obja:", obja.x)

objb=Plus (5)
print("objb:", objb.x)

objc=obja + objb
print("objc:", objc.x)

obja=Plus(0.2)
print("obja:", obja.x)

objb=Plus (0.5)
print("objb:", objb.x)

objc=obja + objb
print("objc:", objc.x)

obja=Plus('2')
print("obja:", obja.x)

objb=Plus('5')
print("objb:", objb.x)

objc=obja + objb
print("objc:", objc.x)

obja=Plus('sun')
print("obja:", obja.x)

objb=Plus('day')
print("objb:", objb.x)

objc=obja + objb
print("objc:", objc.x)

'''
output:
obja: 2
objb: 5
objc: 7
obja: 0.2
objb: 0.5
objc: 0.7
obja: 2
objb: 5
objc: 25
obja: sun
objb: day
objc: sunday
'''
