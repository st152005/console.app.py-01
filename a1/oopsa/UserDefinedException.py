'''
Example for UserDefinedException
'''

class Error(Exception):
    pass
class Negative(Error):
    pass
class Neutral(Error):
    pass
class Positive(Error):
    pass
def kindOfNumeric(x):
    try:
        if x == 0:
            raise Neutral
        elif x > 0:
            raise Positive
        else:
            raise Negative
    except Neutral:
        print(f"{x} is Neutral")
    except Negative:
        print(f"{x} is Negative")
    except Positive:
        print(f"{x} is Positive")


kindOfNumeric(0)
kindOfNumeric(10)
kindOfNumeric(-10)

'''
output:
0 is Neutral
10 is Positive
-10 is Negative
'''
