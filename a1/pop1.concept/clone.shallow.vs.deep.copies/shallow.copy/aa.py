'''
example for clone an object using shallow copy
'''

import copy
L1 = [11, 77, 99]
L2 = copy.copy(L1)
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

1848032410752
1848032452800

L1:  [11, 77, 99]
L2:  [11, 77, 99]

L1:  [11, 77, 99]
L2:  [11, 33, 99]

L1:  [11, 77, 55]
L2:  [11, 33, 99]
'''
