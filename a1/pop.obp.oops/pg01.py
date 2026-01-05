'''
example for operator overloading
'''
class C1:
    def __init__(self, real, image):
        self.real=real
        self.image=image

    def __add__(self, other):
        return C1(self.real + other.real, self.image + other.image)
    def __sub__(self, other):
        return C1(self.real - other.real, self.image - other.image)
    def __mul__(self, other):
        return C1(self.real * other.real, self.image * other.image)
    def __truediv__(self, other):
        return C1(self.real / other.real, self.image / other.image)

obj1=C1(10, 20)

obj2=C1(3, 8)

obj3=obj1 + obj2

obj4=obj1 - obj2

obj5=obj1 * obj2

obj6=obj1 / obj2

print(obj1.real," , " ,obj1.image)
print(obj2.real," , " ,obj2.image)
print(obj3.real," , " ,obj3.image)
print(obj4.real," , " ,obj4.image)
print(obj5.real," , " ,obj5.image)
print(obj6.real," , " ,obj6.image)

'''
output:
10  ,  20
3  ,  8
13  ,  28
7  ,  12
30  ,  160
3.3333333333333335  ,  2.5
'''
