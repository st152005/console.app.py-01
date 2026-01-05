'''
example for String function (strip)
'''

x="   ab  "

print(x)

print(len(x))

print(x.lstrip('  '))

print(len(x.lstrip('  ')))

print(x.rstrip(' '))

print(len(x.rstrip('  ')))

print(x.strip(' '))

print(len(x.strip('  ')))

'''
output:
   ab  
7
ab  
4
   ab
5
ab
2

'''
