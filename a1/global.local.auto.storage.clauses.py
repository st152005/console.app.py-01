'''
example for storage clauses (global, local and auto)
'''

x=100
print('Global variable [x]:', x)
def show():
    y = 50
    print('Global variable [x]:', x)
    print('Local variable [y]:', y)

    def display():
        z = 25
        print('Global variable [x]:', x)
        print('Local variable [y]:', y)
        print('Auto variable [z]:', z)
        return

    display()
    print('Global variable [x]:', x)
    print('Local variable [y]:', y)
    return


show()
print('Global variable [x]:', x)

'''
output:

Global variable [x]: 100
Global variable [x]: 100
Local variable [y]: 50
Global variable [x]: 100
Local variable [y]: 50
Auto variable [z]: 25
Global variable [x]: 100
Local variable [y]: 50
Global variable [x]: 100
'''
