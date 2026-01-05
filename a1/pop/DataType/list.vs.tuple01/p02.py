'''
how to change value of tuple data type variable
'''

t=("jan", "feb", "mar")
print(t, type(t))

t=list(t)
print(t, type(t))

t[1]="dec"
print(t, type(t))

t=tuple(t)
print(t, type(t))

'''
output:
('jan', 'feb', 'mar') <class 'tuple'>
['jan', 'feb', 'mar'] <class 'list'>
['jan', 'dec', 'mar'] <class 'list'>
('jan', 'dec', 'mar') <class 'tuple'>
'''

