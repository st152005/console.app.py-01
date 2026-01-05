'''
example for 'set' data type
'''

st={}
print(st, type(st))

st=set()
print(st, type(st))

st.add(11)
st.add(55)
st.add(33)
st.add(22)
st.add(44)

print(st)

'''
output:
{} <class 'dict'>
set() <class 'set'>
{33, 11, 44, 22, 55}
'''
