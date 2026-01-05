'''
example for copy an object
'''

L1 = [11, 77, 99]
L2 = L1

print(id(L1))
print(id(L2))

print("L1: ", L1)
print("L2: ", L2)

L2[1]=33

print("L1: ", L1)
print("L2: ", L2)

L1[2]=55

print("L1: ", L1)
print("L2: ", L2)

'''
output:
1982537097408
1982537097408
L1:  [11, 77, 99]
L2:  [11, 77, 99]
L1:  [11, 33, 99]
L2:  [11, 33, 99]
L1:  [11, 33, 55]
L2:  [11, 33, 55]
'''
