'''
Example for inheritance with constructor and destructor 
'''

class udrinks:
    def __init__(self):
        print("drinks: constructor")
        return

    def __del__(self):
        print("drinks: destructor")
        return

class uhot(udrinks):
    def __init__(self):
        super(uhot,self).__init__()
        print("hot: constructor")
        return

    def __del__(self):
        print("hot: destructor")
        super(uhot,self).__del__()
        return

class ucoffee(uhot):
    def __init__(self):
        super(ucoffee,self).__init__()
        print("coffee: constructor")
        return

    def  __del__(self):
        print("coffee: destructor")
        super(ucoffee,self).__del__()
        return

#obj=ucoffee()

print("Main indent")

ucoffee()

'''
output:
Main indent
drinks: constructor
hot: constructor
coffee: constructor
coffee: destructor
hot: destructor
drinks: destructor
'''


