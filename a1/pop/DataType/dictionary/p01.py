'''
example for dictionary
'''

er={}
print(er, type(er))

er['rno']=1001
er['sname']="x5"
er['m1']=56.5
er['m2']=63

print(er)
print(er.keys())
print(er.values())

er['total']=er['m1'] + er['m2']
er['avg']=er['total'] / 2
er['result']='Pass' if er['m1'] > 34.4 and er['m2'] > 34.4 else 'Fail'

print(er)
print(er.keys())
print(er.values())

er['m2']=20
print(er)

er['total']=er['m1'] + er['m2']
er['avg']=er['total'] / 2
er['result']='Pass' if er['m1'] > 34.4 and er['m2'] > 34.4 else 'Fail'
print(er)

'''
output:
{} <class 'dict'>
{'rno': 1001, 'sname': 'x5', 'm1': 56.5, 'm2': 63}
dict_keys(['rno', 'sname', 'm1', 'm2'])
dict_values([1001, 'x5', 56.5, 63])
{'rno': 1001, 'sname': 'x5', 'm1': 56.5, 'm2': 63, 'total': 119.5, 'avg': 59.75, 'result': 'Pass'}
dict_keys(['rno', 'sname', 'm1', 'm2', 'total', 'avg', 'result'])
dict_values([1001, 'x5', 56.5, 63, 119.5, 59.75, 'Pass'])
{'rno': 1001, 'sname': 'x5', 'm1': 56.5, 'm2': 20, 'total': 119.5, 'avg': 59.75, 'result': 'Pass'}
{'rno': 1001, 'sname': 'x5', 'm1': 56.5, 'm2': 20, 'total': 76.5, 'avg': 38.25, 'result': 'Fail'}
'''
