'''
Example for how to develop polymorphism(overriding)
'''

class Base:
    def div(self,x,y):
        return x/y

class Derived(Base):
    def div(self,x,y):
        return f"%.02f" %(x / y)

obj=Base()
print(obj.div(10,3))

obj=Derived()
print(obj.div(10,3))


'''
output:
3.333333333333333
3.33
'''
