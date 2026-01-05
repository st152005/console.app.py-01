'''
example for List
'''
L=[]

L.append("mon")
L.append("wed")
L.append("fri")

L.insert(0, "sun")
print(L)

L.insert(2, "tue")
print(L)

L.insert(4, "thu")
print(L)

L.append("sat")
print(L)

'''
output:
['sun', 'mon', 'wed', 'fri']
['sun', 'mon', 'tue', 'wed', 'fri']
['sun', 'mon', 'tue', 'wed', 'thu', 'fri']
['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat']
'''
