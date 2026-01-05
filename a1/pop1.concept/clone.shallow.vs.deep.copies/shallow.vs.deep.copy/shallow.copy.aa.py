'''
example for clone an object using shallow coру
'''

import copy

L1 = [[11, 33], [55, 77]]
L2 = copy.copy(L1)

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

1649656816576
1649614022336

1649612012672
1649612012672

1649612054720
1649612054720

L1: [[11, 33], [55, 77]]
L2: [[11, 33], [55, 77]]

L1: [[11, 33], [55, 99]]
L2: [[11, 33], [55, 99]]

L1: [[11, 77], [55, 99]]
L2: [[11, 77], [55, 99]]

'''
