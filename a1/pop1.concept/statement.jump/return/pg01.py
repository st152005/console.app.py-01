def drinks(c):
    if c=='hot':
        print('coffee, tea and milk')
        return
    elif c=='cool':
        print('7up,pepsi and coke')
        return
    elif c=='soft':
        print('orange, apple and mango juices')
        return
    else:
        print('Invalid drink category...')
        return
    print('Thanks')
    return
drinks('cool')

drinks('COOL')

drinks('soft')

drinks('Soft')

drinks('hot')

drinks('None')

drinks('')

'''
output:

7up,pepsi and coke

Invalid drink category...

orange, apple and mango juices

Invalid drink category...

coffee, tea and milk

Invalid drink category...

Invalid drink category...
'''

