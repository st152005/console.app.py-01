'''
example for id function
'''

print([5,], " address: ", id([5,]))
print([5,], " address: ", id([5,]))

x=[9,]
y=[9,]

print(x, " address: ", id(x))
print(y, " address: ", id(y))

'''
output:
[5]  address:  2639942040704
[5]  address:  2639944312448

[9]  address:  2639942082752
[9]  address:  2639944312448

'''
