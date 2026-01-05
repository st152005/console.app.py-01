'''
example for List
'''
L1=[]
L2=list()

print(L1, type(L1))
print(L2, type(L2))

L1.append(1001)
L1.append("x5")
L1.append(56.5)
L1.append (63)

print(len(L1))

print(L1[0])
print(L1[1]) 
print(L1[2])
print(L1[3])

print(L1[-1]) 
print(L1[-2]) 
print(L1[-3])
print(L1[-4])

'''
output:

[] <class 'list'>
[] <class 'list'>
4
1001
x5
56.5
63
63
56.5
x5
1001
'''
