'''
example for set datatype set and frozenset
'''
x={"aa", "bb", "cc", "BB", "cc", "bb"}
y=frozenset({"aa", "bb", "cc", "BB", "cc", "bb"})

print(x)

print(y)

print(x.update({}))

'''
output:
{'bb', 'cc', 'aa', 'BB'}
frozenset({'bb', 'cc', 'aa', 'BB'})
None
'''
