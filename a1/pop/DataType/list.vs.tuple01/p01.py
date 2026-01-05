'''
Differentiate List and Tuple datatype
'''

L=["sun", "mon", "tue"]
t=("jan", "feb", "mar")

print(L)
print(t)

print(L[1])
print(t[1])

L[1]='sat'
print(L[1])

t[1]='deс'
print(t[1])

'''
output:
['sun', 'mon', 'tue']
('jan', 'feb', 'mar')
mon
feb
sat

TypeError: 'tuple' object does not support item assignment
'''
