'''
Example for clone an object using deep copy
'''

import copy

L1=[11,77,99]
L2=copy.deepcopy(L1)

print(id(L1))
print(id(L2))

print("L1: ",L1)
print("L2: ",L2)

L2[1]=33

print("L1: ",L1)
print("L2: ",L2)

L1[2]=55

print("L1: ",L1)
print("L2: ",L2)

'''
output:

2073656671360
2073656713408

L1:  [11, 77, 99]
L2:  [11, 77, 99]

L1:  [11, 77, 99]
L2:  [11, 33, 99]

L1:  [11, 77, 55]
L2:  [11, 33, 99]

'''
