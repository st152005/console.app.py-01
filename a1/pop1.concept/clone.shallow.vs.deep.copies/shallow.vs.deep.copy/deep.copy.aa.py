'''
example for clone an object using deep copy
'''

import copy

L1 = [[11, 33], [55, 77]]
L2 = copy.deepcopy(L1)

print(id(L1))
print(id(L2))

print(id(L1[0]))
print(id(L2[0]))

print(id(L1[1]))
print(id(L2[1]))

print("L1:", L1)
print("L2:", L2)

L2[1][1]=99

print("L1:", L1)
print("L2:", L2)

L1[0][1]=77

print("L1:", L1)
print("L2:", L2)

'''
output:

1763143739392
1763107711616

1763099851904
1763101730496

1763099893952
1763143789504

L1: [[11, 33], [55, 77]]
L2: [[11, 33], [55, 77]]

L1: [[11, 33], [55, 77]]
L2: [[11, 33], [55, 99]]

L1: [[11, 77], [55, 77]]
L2: [[11, 33], [55, 99]]
'''
